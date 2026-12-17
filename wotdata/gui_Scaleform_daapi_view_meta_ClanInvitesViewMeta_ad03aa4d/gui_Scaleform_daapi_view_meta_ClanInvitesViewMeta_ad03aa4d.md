# gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:55Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ClanInvitesViewMeta", 
    "ClanInvitesWindowAbstractTabView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_ClanInvitesWindowAbstractTabView__removePaginatorHandlers", 
    "_dispose", 
    "_enableRefreshBtn", 
    "_getCurrentPaginator", 
    "_getDefaultFilterName", 
    "_getPaginatorByFilterName", 
    "_getSecondSortFields", 
    "_getViewAlias", 
    "_makeData", 
    "_makeFilters", 
    "_onAttachedToWindow", 
    "_onListItemsUpdated", 
    "_onListUpdated", 
    "_populate", 
    "_sendRefreshRequest", 
    "_sendResetRequest", 
    "_sendShowMoreRequest", 
    "_sendSortRequest", 
    "_showDummyByFilterName", 
    "_updateFiltersState", 
    "clanInfo", 
    "currentFilterName", 
    "filterBy", 
    "formatInvitesCount", 
    "onClanInfoReceived", 
    "onMembersListChanged", 
    "onSortChanged", 
    "paginatorsController", 
    "refreshTable", 
    "resyncClanInfo", 
    "showMore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanInvitesWindowAbstractTabViewMeta.ClanInvitesWindowAbstractTabViewMeta", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._ClanInvitesWindowAbstractTabView__removePaginatorHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._enableRefreshBtn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "toolTip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getCurrentPaginator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getDefaultFilterName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getPaginatorByFilterName

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getSecondSortFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._makeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._makeFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onAttachedToWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onListItemsUpdated

- Kind: method
- Signature: (self, paginator, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paginator", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onListUpdated

- Kind: method
- Signature: (self, selectedID, isFullUpdate, isReqInCoolDown, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "selectedID", 
      "isFullUpdate", 
      "isReqInCoolDown", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendRefreshRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paginator", 
      "sort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendResetRequest

- Kind: method
- Signature: (self, paginator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paginator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendShowMoreRequest

- Kind: method
- Signature: (self, paginator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paginator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendSortRequest

- Kind: method
- Signature: (self, paginator, sort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paginator", 
      "sort"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._showDummyByFilterName

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._updateFiltersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.currentFilterName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.filterBy

- Kind: method
- Signature: (self, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.formatInvitesCount

- Kind: method
- Signature: (self, paginator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paginator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onClanInfoReceived

- Kind: method
- Signature: (self, clanDbID, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onMembersListChanged

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onSortChanged

- Kind: method
- Signature: (self, dataProvider, sort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataProvider", 
      "sort"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.paginatorsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.refreshTable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.resyncClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.showMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.showWaiting

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.py", 
    "first_line": 141, 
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

- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._ClanInvitesWindowAbstractTabView__removePaginatorHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._enableRefreshBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getCurrentPaginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getDefaultFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getPaginatorByFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getSecondSortFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._getViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._makeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._makeFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onAttachedToWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onListItemsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._onListUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendRefreshRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendResetRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendShowMoreRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._sendSortRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._showDummyByFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView._updateFiltersState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.filterBy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.formatInvitesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onClanInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.onSortChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.refreshTable (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.resyncClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.showMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.clanInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.currentFilterName (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView.paginatorsController (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — INHERITS → gui.Scaleform.daapi.view.meta.ClanInvitesWindowAbstractTabViewMeta.ClanInvitesWindowAbstractTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanInvitesViewMeta.ClanInvitesWindowAbstractTabView — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:55Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 35 relationships.
