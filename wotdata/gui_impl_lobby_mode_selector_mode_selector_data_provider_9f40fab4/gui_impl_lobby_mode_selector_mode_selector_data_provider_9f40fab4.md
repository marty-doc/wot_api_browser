# gui.impl.lobby.mode_selector.mode_selector_data_provider runtime API

- Module: gui.impl.lobby.mode_selector.mode_selector_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:21Z
- Symbols: 162
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.mode_selector_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EpicModeSelectorItem", 
    "IGlobalListener", 
    "ILobbyContext", 
    "MapboxModeSelectorItem", 
    "ModeSelectorColumns", 
    "ModeSelectorDataProvider", 
    "ModeSelectorLegacyItem", 
    "OrderedDict", 
    "PREBATTLE_ACTION_NAME", 
    "RandomModeSelectorItem", 
    "RankedModeSelectorItem", 
    "SafeEvent", 
    "SpecModeSelectorItem", 
    "StrongholdsModeSelectorItem", 
    "TrainingsModeSelectorItem", 
    "WinbackModeSelectorItem", 
    "_logger", 
    "battle_selector_items", 
    "collectModeSelectorItem", 
    "defaultdict", 
    "dependency", 
    "g_prbLoader", 
    "logging", 
    "registerModeSelectorItem", 
    "typing"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_EpicModeSelectorItem__epicController", 
    "_EpicModeSelectorItem__fillViewModel", 
    "_EpicModeSelectorItem__onEpicUpdate", 
    "_EpicModeSelectorItem__onEventEnded", 
    "_EpicModeSelectorItem__resetViewModel", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel

- Kind: method
- Signature: (vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_MapboxModeSelectorItem__fillViewModel", 
    "_MapboxModeSelectorItem__getCurrentSeasonDate", 
    "_MapboxModeSelectorItem__getDate", 
    "_MapboxModeSelectorItem__getNotActiveStatus", 
    "_MapboxModeSelectorItem__mapboxCtrl", 
    "_MapboxModeSelectorItem__onPrimeTimeStatusUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNeedToHideCard", 
    "_onDisposing", 
    "_onInitializing", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate

- Kind: method
- Signature: (self, date)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "date"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isNeedToHideCard

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.calendarTooltipText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COLUMN_0", 
    "COLUMN_1", 
    "COLUMN_2", 
    "COLUMN_3", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_columns.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "MAX_COLUMN_SIZE", 
    "_ModeSelectorDataProvider__createItems", 
    "_ModeSelectorDataProvider__getItems", 
    "_ModeSelectorDataProvider__initializeItem", 
    "_ModeSelectorDataProvider__lobbyContext", 
    "_ModeSelectorDataProvider__onServerSettingsChange", 
    "_clearItem", 
    "_clearItems", 
    "_getModeSelectorLegacyItem", 
    "_getSelectedItem", 
    "_initializeModeSelectorItems", 
    "_items", 
    "_onCardChangeHandler", 
    "_updateItems", 
    "_updateItemsPosition", 
    "_updateSelection", 
    "dispose", 
    "forceRefresh", 
    "getItemByIndex", 
    "hasNewIndicator", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "itemList", 
    "onListChanged", 
    "onPrbEntitySwitched", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getModeSelectorLegacyItem

- Kind: method
- Signature: (modeName, selectorItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeName", 
      "selectorItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._initializeModeSelectorItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._onCardChangeHandler

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItemsPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.forceRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.getItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.hasNewIndicator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemoButtonEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemonstrator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.itemList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.select

- Kind: method
- Signature: (modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/random_mode_selector_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_RankedModeSelectorItem__fillRankData", 
    "_RankedModeSelectorItem__fillRankedWidget", 
    "_RankedModeSelectorItem__getRankedBattlesSeasonName", 
    "_RankedModeSelectorItem__getRankedName", 
    "_RankedModeSelectorItem__getRankedNotActiveStatus", 
    "_RankedModeSelectorItem__getTimeLeft", 
    "_RankedModeSelectorItem__onGameModeUpdated", 
    "_RankedModeSelectorItem__rankedBattleController", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_onDisposing", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData

- Kind: method
- Signature: (model, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "rank"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._getDisabledTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SpecModeSelectorItem__guiLoader", 
    "_SpecModeSelectorItem__onListReceived", 
    "_SpecModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived

- Kind: method
- Signature: (self, sessions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdsModeSelectorItem__clanInfoUpdateHandler", 
    "_StrongholdsModeSelectorItem__resolveClanText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TrainingsModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "_onListReceived"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/trainings_mode_selector_item.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/trainings_mode_selector_item.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/trainings_mode_selector_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_WinbackModeSelectorItem__fillCardModel", 
    "_WinbackModeSelectorItem__onAccountSettingsChanging", 
    "_WinbackModeSelectorItem__onModeSelectorPopoverEvent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "getViewModel", 
    "isSelected", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.collectModeSelectorItem

- Kind: function
- Signature: (prbActionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbActionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.registerModeSelectorItem

- Kind: function
- Signature: (prbActionName, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbActionName", 
      "itemCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isNeedToHideCard (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.calendarTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getModeSelectorLegacyItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._initializeModeSelectorItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._onCardChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItemsPosition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateSelection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.dispose (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.forceRefresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.getItemByIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.select (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.hasNewIndicator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemoButtonEnabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemonstrator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.itemList (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.isSelected (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_data_provider — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:21Z | runtime_introspection | Read-only REPL inventory: 162 symbols and 168 relationships.
