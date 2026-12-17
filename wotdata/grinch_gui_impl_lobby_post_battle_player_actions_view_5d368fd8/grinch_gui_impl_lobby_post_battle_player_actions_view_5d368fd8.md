# grinch.gui.impl.lobby.post_battle.player_actions_view runtime API

- Module: grinch.gui.impl.lobby.post_battle.player_actions_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:29Z
- Symbols: 170
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.post_battle.player_actions_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IConnectionManager", 
    "IGlobalListener", 
    "IPlatoonController", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "PlayerActionsView", 
    "PrbAction", 
    "SendInvitesCtx", 
    "USER_ACTION_ID", 
    "UsersStorage", 
    "ViewImpl", 
    "_CONTACT_ACTIONS", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "proto_getter", 
    "shared_events", 
    "showSentInviteMessage", 
    "typing"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener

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

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener", 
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

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener", 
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

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener", 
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

### grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener", 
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

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_PlayerActionsView__connectionMgr", 
    "_PlayerActionsView__platoonCtrl", 
    "_PlayerActionsView__userStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canActOnPlayer", 
    "_canSendPlatoonInvite", 
    "_finalize", 
    "_getEvents", 
    "_getUserName", 
    "_isInGrinchPlatoon", 
    "_iterateTeamsPlayers", 
    "_onLoading", 
    "_onUserActionReceived", 
    "_updatePlayersState", 
    "addFriend", 
    "blockPlayer", 
    "canInviteToPlatoon", 
    "inviteToPlatoon", 
    "isBlocked", 
    "isFriend", 
    "onPrbEntitySwitched", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayersListChanged", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "removeFriend", 
    "showPlayerServiceRecord", 
    "unblockPlayer", 
    "writeMessage"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canActOnPlayer

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canSendPlatoonInvite

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getUserName

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._isInGrinchPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._iterateTeamsPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onUserActionReceived

- Kind: method
- Signature: (self, actionID, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._updatePlayersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.addFriend

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.blockPlayer

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.canInviteToPlatoon

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.inviteToPlatoon

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isBlocked

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isFriend

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerAdded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerRemoved

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/post_battle/player_actions_view.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.removeFriend

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.showPlayerServiceRecord

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.unblockPlayer

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.writeMessage

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getDatabaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.post_battle.player_actions_view.showSentInviteMessage

- Kind: function
- Signature: (user=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 390, 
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

- grinch.gui.impl.lobby.post_battle.player_actions_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.disconnect (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isConnected (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.isStandalone (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.areaID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.availableHosts (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.databaseID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.loginName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserName (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager.url (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.destroyUI (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getChannelController (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPermissions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getQueueType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInQueue (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isInSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.startSearch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor.get (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canActOnPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._canSendPlatoonInvite (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._getUserName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._isInGrinchPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView._updatePlayersState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.addFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.blockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.canInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.inviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.isFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitMembersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerAdded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.onUnitPlayersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.removeFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.showPlayerServiceRecord (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.unblockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.writeMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbDispatcher (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView.prbEntity (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getComment (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx.getRequestType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.SendInvitesCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getCachedData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._getServerRevKey (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._setCachedData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addEmptyGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.addUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.all (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.clearBreakers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getCount (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getEmptyGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getGroupsDict (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getOpenedGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.getUserGuiType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isClanMember (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupEmpty (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.isGroupExists (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.markAsBreaker (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.reduce (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeTags (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.removeUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setClanMembersList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setOpenedGroups (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.setUser (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage.switch (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter.get (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.player_actions_view.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.player_actions_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.player_actions_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:29Z | runtime_introspection | Read-only REPL inventory: 170 symbols and 180 relationships.
