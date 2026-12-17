# story_mode.gui.prb_control.entities.pre_queue.entity runtime API

- Module: story_mode.gui.prb_control.entities.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:16Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### story_mode.gui.prb_control.entities.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "DequeueCtx", 
    "FUNCTIONAL_FLAG", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IStoryModeController", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "StoryModeActionsValidator", 
    "StoryModeEntity", 
    "StoryModeEntryPoint", 
    "StoryModePermissions", 
    "StoryModeQueueCtx", 
    "Waiting", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "getOpenedPrebattleView", 
    "prbDispatcherProperty", 
    "showQueueWindow", 
    "storage_getter", 
    "tasksAvailableCheck", 
    "waitForLobby", 
    "wg_async", 
    "wg_await"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "STORY_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext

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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext", 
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

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_accountComponent", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_guiCtx", 
    "_loadHangar", 
    "_makeQueueCtxByAction", 
    "_skippedShowGUI", 
    "_validateParentControl", 
    "canDoActionWithoutVehicle", 
    "doAction", 
    "doSelectAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getPermissions", 
    "init", 
    "lobbyContext", 
    "onEnqueued", 
    "prbDispatcher", 
    "queue", 
    "storage", 
    "storyModeCtrl", 
    "uiLoader"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._accountComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._guiCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._loadHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._skippedShowGUI

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.canDoActionWithoutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getPermissions

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.onEnqueued

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/permissions.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### story_mode.gui.prb_control.entities.pre_queue.entity.getOpenedPrebattleView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.prbDispatcherProperty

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

### story_mode.gui.prb_control.entities.pre_queue.entity.showQueueWindow

- Kind: function
- Signature: (isSkipButtonVisible=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isSkipButtonVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.entity.tasksAvailableCheck

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.waitForLobby

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.entity.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx.getRequestType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._createActionsValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doDequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._exitFromQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._goToQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._loadHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._makeQueueCtxByAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._validateParentControl (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doSelectAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.exitFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getConfirmDialogMeta (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getPermissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.onEnqueued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.queue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._accountComponent (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._guiCtx (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._skippedShowGUI (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.prbDispatcher (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions.canCreateSquad (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting._Waiting__getWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.cancelCallback (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.close (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getSuspendedWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaitingView (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.hide (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isOpened (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isResumeLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isSuspended (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.resume (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.rollback (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.show (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.snapshort (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.suspend (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- story_mode.gui.prb_control.entities.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:16Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 192 relationships.
