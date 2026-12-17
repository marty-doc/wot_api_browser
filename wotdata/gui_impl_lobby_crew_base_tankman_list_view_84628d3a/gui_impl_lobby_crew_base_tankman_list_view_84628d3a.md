# gui.impl.lobby.crew.base_tankman_list_view runtime API

- Module: gui.impl.lobby.crew.base_tankman_list_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:33Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.base_tankman_list_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseCrewSoundView", 
    "BaseTankmanListView", 
    "DismissedToggleTooltip", 
    "IAppLoader", 
    "NO_SLOT", 
    "NO_VEHICLE_ID", 
    "R", 
    "TooltipConstants", 
    "_START_CARDS_LIMIT", 
    "args2params", 
    "createBackportTooltipContent", 
    "dependency", 
    "dialogs", 
    "playRecruitVoiceover", 
    "recruit_helper", 
    "restore_contoller"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseCrewSoundView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillRecruits", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getEvents", 
    "_onLoadCards", 
    "_onPlayVoiceover", 
    "_onTankmanRestore", 
    "_onTankmenBufferUpdated", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruits

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cardsList", 
      "limit", 
      "offset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmen

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cardsList", 
      "limit", 
      "offset"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onLoadCards

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onPlayVoiceover

- Kind: method
- Signature: (self, recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmanRestore

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmenBufferUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/base_tankman_list_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip"
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_tankman_list_view.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tooltip_constants.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view._START_CARDS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.base_tankman_list_view.args2params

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

### gui.impl.lobby.crew.base_tankman_list_view.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "specialAlias", 
      "specialArgs", 
      "isSpecial", 
      "tooltip", 
      "tooltipData", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.base_tankman_list_view.playRecruitVoiceover

- Kind: function
- Signature: (voiceoverParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "voiceoverParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 157, 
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

- gui.impl.lobby.crew.base_tankman_list_view.BaseCrewSoundView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.base_tankman_list_view.DismissedToggleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.base_tankman_list_view.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.base_tankman_list_view — IMPORTS → gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.base_tankman_list_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:33Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.
