# gui.impl.lobby.crew.states runtime API

- Module: gui.impl.lobby.crew.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:01Z
- Symbols: 241
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BarracksState", 
    "BarracksView", 
    "GuiImplViewLobbyState", 
    "ICrewController", 
    "IGuiLoader", 
    "IItemsCache", 
    "LobbyStateDescription", 
    "MemberChangeState", 
    "MemberChangeView", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "PersonalCaseState", 
    "QuickTrainingState", 
    "QuickTrainingView", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TankChangeState", 
    "TankChangeView", 
    "TankmanContainerView", 
    "TransitionType", 
    "ViewKey", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_RemovableFromHistoryMixin", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "showCrewAboutView", 
    "typing"
  ]
}

### gui.impl.lobby.crew.states.BarracksState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.crew.states.BarracksState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_BarracksView__berthPrice", 
    "_BarracksView__berthsInPack", 
    "_BarracksView__dataProviders", 
    "_BarracksView__defaultBerthPrice", 
    "_BarracksView__fillCardList", 
    "_BarracksView__filterPanelWidget", 
    "_BarracksView__filterState", 
    "_BarracksView__hasFilters", 
    "_BarracksView__initFilterPanelWidget", 
    "_BarracksView__onBerthsPricesChanged", 
    "_BarracksView__onClickBuyBerth", 
    "_BarracksView__onFilterStateUpdated", 
    "_BarracksView__onInventoryUpdate", 
    "_BarracksView__onJunkTankmanChanged", 
    "_BarracksView__onNewRecruits", 
    "_BarracksView__onNewTankmanHovered", 
    "_BarracksView__onPlayTankmanVoiceover", 
    "_BarracksView__onResetFilters", 
    "_BarracksView__onRetireUndertrained", 
    "_BarracksView__onTankmanDismiss", 
    "_BarracksView__onTankmanRecruit", 
    "_BarracksView__onTankmanSelected", 
    "_BarracksView__onTankmenBerthsCountUpdate", 
    "_BarracksView__onTankmenBufferUpdated", 
    "_BarracksView__recruitsForVisit", 
    "_BarracksView__refreshRecruitsForVisit", 
    "_BarracksView__showHangar", 
    "_BarracksView__tankmenStatsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillTankmanCard", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_onVehicleLockChanged", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "_updateJunkTankmenBtn", 
    "createContextMenu", 
    "createToolTipContent", 
    "crewController", 
    "eventsCache", 
    "itemsCache", 
    "restore", 
    "specialSounds", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
  ]
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__fillCardList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__initFilterPanelWidget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onBerthsPricesChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onClickBuyBerth

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onJunkTankmanChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewRecruits

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewTankmanHovered

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onPlayTankmanVoiceover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onRetireUndertrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanDismiss

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanRecruit

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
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

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBerthsCountUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBufferUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__refreshRecruitsForVisit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__showHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

### gui.impl.lobby.crew.states.BarracksView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.BarracksView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.BarracksView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

### gui.impl.lobby.crew.states.BarracksView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

### gui.impl.lobby.crew.states.BarracksView._updateJunkTankmenBtn

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/barracks_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.BarracksView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

### gui.impl.lobby.crew.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.ICrewController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getWidgetData", 
    "onJunkStatusChanged", 
    "setWidgetData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.states.ICrewController.getWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.ICrewController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.ICrewController.setWidgetData

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.ICrewController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.IGuiLoader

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

### gui.impl.lobby.crew.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader", 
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

### gui.impl.lobby.crew.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader", 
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

### gui.impl.lobby.crew.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

### gui.impl.lobby.crew.states.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.states.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

### gui.impl.lobby.crew.states.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

### gui.impl.lobby.crew.states.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

### gui.impl.lobby.crew.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.states.MemberChangeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_MemberChangeState__crewController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.crew.states.MemberChangeState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_MemberChangeView__changeRoleAndEquipConfirm", 
    "_MemberChangeView__createTankmanModelByTankman", 
    "_MemberChangeView__equipTankman", 
    "_MemberChangeView__getPopoverGroupSettings", 
    "_MemberChangeView__isChangeRoleDiscountAvailable", 
    "_MemberChangeView__roleChangeDiscountPercent", 
    "_MemberChangeView__updateTankmanData", 
    "_MemberChangeView__updatedRoleChangeCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createDataProvider", 
    "_fillRecruitCard", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillTankmenList", 
    "_fillViewModel", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getCallbacks", 
    "_getDefaultFilters", 
    "_getEvents", 
    "_onChangeSlotIdx", 
    "_onClose", 
    "_onCrewChanged", 
    "_onDataChanged", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onItemsCacheSyncCompleted", 
    "_onLoading", 
    "_onPlayRecruitVoiceover", 
    "_onRecruitNewTankman", 
    "_onRecruitSelected", 
    "_onResetFilters", 
    "_onTankmanRestore", 
    "_onTankmanSelected", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_recruitsProvider", 
    "_setWidgets", 
    "_tankmenProvider", 
    "itemsCache", 
    "restore", 
    "selectSlot", 
    "specialSounds", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
    "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
  ]
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm

- Kind: method
- Signature: (self, newTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__createTankmanModelByTankman

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__equipTankman

- Kind: method
- Signature: (self, newTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__getPopoverGroupSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__roleChangeDiscountPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updateTankmanData

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updatedRoleChangeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cardsList", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmen

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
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
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmenList

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cardsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._getDefaultFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onChangeSlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onCrewChanged

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onPlayRecruitVoiceover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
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

### gui.impl.lobby.crew.states.MemberChangeView._onRecruitNewTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onRecruitSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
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

### gui.impl.lobby.crew.states.MemberChangeView._onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onTankmanRestore

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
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

### gui.impl.lobby.crew.states.MemberChangeView._onTankmanSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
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

### gui.impl.lobby.crew.states.MemberChangeView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, lockReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "lockReason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._onWidgetChangeCrewClick

- Kind: method
- Signature: (self, _, slotIdx, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "slotIdx", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.MemberChangeView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView.selectSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.MemberChangeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/member_change_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.states.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.states.PersonalCaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PersonalCaseState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

### gui.impl.lobby.crew.states.PersonalCaseState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.PersonalCaseState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_QuickTrainingState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

### gui.impl.lobby.crew.states.QuickTrainingState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getCallbacks", 
    "_getComponents", 
    "_getContext", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "_goToProfile", 
    "_onAbout", 
    "_onCardMouseLeave", 
    "_onEmptySlotClick", 
    "_onFreeXpChange", 
    "_onGoodiesUpdate", 
    "_onInventoryChange", 
    "_onLoaded", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "onBringToFront", 
    "setSelectedTman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

### gui.impl.lobby.crew.states.QuickTrainingView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getContext

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getCrewWidgetBaseData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._getInteractionControllerCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._goToProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onAbout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onCardMouseLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onFreeXpChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onGoodiesUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onInventoryChange

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView.onBringToFront

- Kind: method
- Signature: (self, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentWindow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView.setSelectedTman

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.QuickTrainingView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

### gui.impl.lobby.crew.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.impl.lobby.crew.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.SubScopeTopLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.crew.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_TankChangeState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

### gui.impl.lobby.crew.states.TankChangeState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_TankChangeView__dataProvider", 
    "_TankChangeView__fillVehicleList", 
    "_TankChangeView__filterState", 
    "_TankChangeView__isValidForTraining", 
    "_TankChangeView__selectedTmanInvID", 
    "_TankChangeView__tankman", 
    "_TankChangeView__updateModelsData", 
    "_TankChangeView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_fillViewModel", 
    "_filterPanelWidget", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getCallbacks", 
    "_getEvents", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onInventoryUpdate", 
    "_onLoading", 
    "_onMembersUpdate", 
    "_onResetFilters", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleSelected", 
    "_onVehicleUpdated", 
    "_setWidgets", 
    "createToolTip", 
    "getFilterTypeVehicle", 
    "getTooltipData", 
    "itemsCache", 
    "platoonCtrl", 
    "restore", 
    "selectedTmanInvID", 
    "tankman", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__fillVehicleList

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__isValidForTraining

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__updateModelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._findWidgetSlotNextIdx

- Kind: method
- Signature: (self, tankmanID, slotIDX)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIDX"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._onVehicleSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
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

### gui.impl.lobby.crew.states.TankChangeView._onVehicleUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TankChangeView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TankChangeView.getFilterTypeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView.getTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tank_change_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankChangeView.selectedTmanInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankChangeView.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankChangeView.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankChangeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankmanContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_TankmanContainerView__changeTab", 
    "_TankmanContainerView__createTab", 
    "_TankmanContainerView__getNewSkinsAmount", 
    "_TankmanContainerView__onAccountSettingsChanging", 
    "_TankmanContainerView__selectTankman", 
    "_TankmanContainerView__stopAnimations", 
    "_TankmanContainerView__updateNewSkinsCounter", 
    "_TankmanContainerView__updateTabs", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_activeTab", 
    "_createdTabs", 
    "_fillViewModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isContentHidden", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onFocus", 
    "_onLoading", 
    "_onSkinsUpdate", 
    "_onTabChange", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_setBackButtonLabel", 
    "_setWidgets", 
    "_tankmanInvID", 
    "currentTabId", 
    "gui", 
    "itemsCache", 
    "onTabChanged", 
    "paramsView", 
    "setAnimationInProgress", 
    "toggleContentVisibility", 
    "updateTTCWithSkillName", 
    "updateTabId", 
    "updateTankmanId", 
    "vehicleID", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__changeTab

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__createTab

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__getNewSkinsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__selectTankman

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__stopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateTabs

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._fillViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotAutoSelect

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotClick

- Kind: method
- Signature: (self, tankmanID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onSkinsUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onTabChange

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotAutoSelect

- Kind: method
- Signature: (self, tankmanInvID, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotClick

- Kind: method
- Signature: (self, tankmanInvID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanInvID", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._setBackButtonLabel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView._setWidgets

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.currentTabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

### gui.impl.lobby.crew.states.TankmanContainerView.setAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.toggleContentVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.updateTTCWithSkillName

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.updateTabId

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.updateTankmanId

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.TankmanContainerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

### gui.impl.lobby.crew.states.TankmanContainerView.widgetAutoSelectSlot

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tankman_container_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.impl.lobby.crew.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.crew.states._BackNavigationGeneratedNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.impl.lobby.crew.states._RemovableFromHistoryMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canBeRemovedFromHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.states._RemovableFromHistoryMixin.canBeRemovedFromHistory

- Kind: method
- Signature: (self, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.states._RemovableFromHistoryMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.registerTransitions

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/states.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.states.showCrewAboutView

- Kind: function
- Signature: (navigateFrom=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "navigateFrom"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1061, 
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

- gui.impl.lobby.crew.states.BarracksState — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksState — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__fillCardList (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__initFilterPanelWidget (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onBerthsPricesChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onClickBuyBerth (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onJunkTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewTankmanHovered (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onPlayTankmanVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onRetireUndertrained (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanRecruit (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBerthsCountUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__refreshRecruitsForVisit (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._BarracksView__showHangar (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView._updateJunkTankmenBtn (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.states.BarracksView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.BarracksView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.BarracksView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.BarracksView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.BarracksView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView — INHERITS → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crew.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.crew.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.ICrewController — DECLARES_METHOD → gui.impl.lobby.crew.states.ICrewController.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.states.ICrewController — DECLARES_METHOD → gui.impl.lobby.crew.states.ICrewController.setWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.states.ICrewController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.states.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.states.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.states.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__createTankmanModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__equipTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__getPopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updateTankmanData (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updatedRoleChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._createDataProvider (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillTankmenList (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onChangeSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onCrewChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onPlayRecruitVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onRecruitNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onRecruitSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView.selectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.MemberChangeView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__roleChangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.MemberChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeView — INHERITS → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState.compareParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — DECLARES_METHOD → gui.impl.lobby.crew.states.PersonalCaseState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState — INHERITS → gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.PersonalCaseState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState.compareParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState — INHERITS → gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._goToProfile (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onInventoryChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_METHOD → gui.impl.lobby.crew.states.QuickTrainingView.setSelectedTman (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.QuickTrainingView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.QuickTrainingView — INHERITS → gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.crew.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.crew.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.crew.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.crew.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.crew.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState — INHERITS → gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._TankChangeView__fillVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._TankChangeView__isValidForTraining (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._TankChangeView__updateModelsData (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onVehicleSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._onVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView.getFilterTypeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankChangeView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankChangeView.selectedTmanInvID (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankChangeView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankChangeView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__changeTab (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__createTab (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__getNewSkinsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__selectTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__stopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onSkinsUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onTabChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.toggleContentVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.updateTTCWithSkillName (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.updateTabId (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_METHOD → gui.impl.lobby.crew.states.TankmanContainerView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankmanContainerView.currentTabId (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankmanContainerView — DECLARES_PROPERTY → gui.impl.lobby.crew.states.TankmanContainerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankmanContainerView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crew.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.crew.states._BackNavigationGeneratedNavigationEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.impl.lobby.crew.states._RemovableFromHistoryMixin — DECLARES_METHOD → gui.impl.lobby.crew.states._RemovableFromHistoryMixin.canBeRemovedFromHistory (Runtime class dictionary)
- gui.impl.lobby.crew.states._RemovableFromHistoryMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.crew.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:01Z | runtime_introspection | Read-only REPL inventory: 241 symbols and 244 relationships.
