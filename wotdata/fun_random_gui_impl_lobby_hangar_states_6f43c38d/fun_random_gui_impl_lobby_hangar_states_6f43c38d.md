# fun_random.gui.impl.lobby.hangar.states runtime API

- Module: fun_random.gui.impl.lobby.hangar.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:25Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "DefaultFunRandomHangarState", 
    "FUNRANDOM_ALIASES", 
    "FunRandomHangarState", 
    "FunRandomLoadoutState", 
    "FunRandomShellsLoadoutState", 
    "FunSubModeImpl", 
    "FunSubModesWatcher", 
    "HangarState", 
    "HijackTransition", 
    "IFunRandomController", 
    "R", 
    "SFViewLobbyState", 
    "SubScopeSubLayerState", 
    "TransitionType", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_ConsumablesLoadoutStatePrototype", 
    "_EquipmentLoadoutStatePrototype", 
    "_FunRandomConsumablesLoadoutStatePrototype", 
    "_FunRandomEquipmentLoadoutStatePrototype", 
    "_FunRandomInstructionsLoadoutStatePrototype", 
    "_FunRandomLoadoutConfirmStateProto", 
    "_FunRandomLoadoutStateProto", 
    "_FunRandomShellsLoadoutStatePrototype", 
    "_HangarStateProto", 
    "_InstructionsLoadoutStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_LoadoutStatePrototype", 
    "_ShellsLoadoutStatePrototype", 
    "absolute_import", 
    "dependency", 
    "generateBasicHangarStateClasses", 
    "generateBasicLoadoutStateClasses", 
    "hasDesiredSubMode", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FUNRANDOM_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState"
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState"
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState"
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState"
}

### fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModeImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.states.HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HangarState"
}

### fun_random.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HangarState"
}

### fun_random.gui.impl.lobby.hangar.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HijackTransition"
}

### fun_random.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HijackTransition"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### fun_random.gui.impl.lobby.hangar.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### fun_random.gui.impl.lobby.hangar.states.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutConfirmStateProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunRandomLoadoutStateProto__invalidateSubMode", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._FunRandomLoadoutStateProto__invalidateSubMode

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HangarStateProto__funRandomController", 
    "_HangarStateProto__hijackTransitionCondition", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto._HangarStateProto__hijackTransitionCondition

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
}

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
}

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoadoutStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onExited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype"
}

### fun_random.gui.impl.lobby.hangar.states.generateBasicHangarStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.hangar.states.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.hangar.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.hangar.states.registerTransitions

- Kind: function
- Signature: (machine)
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

- fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FUNRANDOM_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState — INHERITS → fun_random.gui.impl.lobby.hangar.states._HangarStateProto (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState — INHERITS → fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState — INHERITS → fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunSubModeImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutConfirmStateProto — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._FunRandomLoadoutStateProto__invalidateSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._HangarStateProto._HangarStateProto__hijackTransitionCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._HangarStateProto.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ — INHERITS → fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:25Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 104 relationships.
