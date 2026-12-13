# last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:34Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AppealCMHandler", 
    "CREATE_LS_SQUAD", 
    "EXCLUDE_CM_CLASS", 
    "HIGHLIGHT_COLOR", 
    "ILSController", 
    "LSAppealCMHandler", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "R", 
    "USER", 
    "UnitUserCMHandler", 
    "WindowLayer", 
    "absolute_import", 
    "adisp", 
    "backport", 
    "createLSSquadHandler", 
    "dependency", 
    "findFirst", 
    "lsSquadOptionBuilder", 
    "showHangar"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addAppealInfo", 
    "_addVehicleInfo", 
    "_clearFlashValues", 
    "_createSubMenuItem", 
    "_getSubmenuData", 
    "_initFlashValues", 
    "_isAppealsForTopicEnabled", 
    "denunciator", 
    "fini", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._addAppealInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._addVehicleInfo

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._createSubMenuItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._getSubmenuData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._isAppealsForTopicEnabled

- Kind: method
- Signature: (self, topic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.denunciator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.CREATE_LS_SQUAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.HIGHLIGHT_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.USER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_addMutedInfo", 
    "_addPrebattleInfo", 
    "_addSquadInfo", 
    "_addStrongholdsInfo", 
    "_canGiveEquipmentCommander", 
    "_canGiveLeadership", 
    "_canKick", 
    "_canTakeEquipmentCommander", 
    "_canTakeLeadership", 
    "bwProto", 
    "fini", 
    "giveEquipmentCommander", 
    "giveLeadership", 
    "isSquadCreator", 
    "kickPlayerFromUnit", 
    "onCommanderIsReady", 
    "onUnitMembersListChanged", 
    "onUnitPlayerRemoved", 
    "takeLeadership"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addMutedInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addPrebattleInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addSquadInfo

- Kind: method
- Signature: (self, options, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addStrongholdsInfo

- Kind: method
- Signature: (self, userCMInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canGiveEquipmentCommander

- Kind: method
- Signature: (self, equipmentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canGiveLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canTakeEquipmentCommander

- Kind: method
- Signature: (self, equipmentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canTakeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.giveEquipmentCommander

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.giveLeadership

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.isSquadCreator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.kickPlayerFromUnit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.takeLeadership

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.createLSSquadHandler

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.lsSquadOptionBuilder

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.showHangar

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

- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._addAppealInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._clearFlashValues (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._createSubMenuItem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._getSubmenuData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._initFlashValues (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler._isAppealsForTopicEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.denunciator (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler.vehicleCD (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.AppealCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler.onOptionSelect (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.LSAppealCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.USER — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addMutedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addSquadInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._addStrongholdsInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canGiveEquipmentCommander (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canGiveLeadership (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canKick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canTakeEquipmentCommander (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler._canTakeLeadership (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.giveEquipmentCommander (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.giveLeadership (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.isSquadCreator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.kickPlayerFromUnit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onCommanderIsReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler.takeLeadership (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.UnitUserCMHandler — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers — IMPORTS → adisp (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:34Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 65 relationships.
