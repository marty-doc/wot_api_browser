# gui.impl.lobby.crew.barracks_view runtime API

- Module: gui.impl.lobby.crew.barracks_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:32Z
- Symbols: 325
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.barracks_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "BARRACKS_CONSTANTS", 
    "BackportContextMenuWindow", 
    "BarracksView", 
    "BarracksViewModel", 
    "BaseTankmanListView", 
    "BunksConfirmDiscountTooltip", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CompoundDataProvider", 
    "CrewBannerWidget", 
    "Currency", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GUI_ITEM_TYPE", 
    "ICrewController", 
    "IEventsCache", 
    "IItemsCache", 
    "IRestoreController", 
    "ISpecialSoundCtrl", 
    "Persistor", 
    "R", 
    "RecruitsDataProvider", 
    "RetireUndertrainedTooltip", 
    "SEARCH_MAX_LENGTH", 
    "TankmanKind", 
    "TankmanModel", 
    "TankmenDataProvider", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createContextMenuData", 
    "dependency", 
    "dialogs", 
    "g_playerEvents", 
    "getBethsSlotsCount", 
    "getNationSettings", 
    "getTankmanKindSettings", 
    "getTankmanRoleSettings", 
    "getVehicleGradeSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "nations", 
    "recruit_helper", 
    "restore_contoller", 
    "setRecruitTankmanModel", 
    "setTankmanModel", 
    "setTmanSkillsModel", 
    "showHangar", 
    "showJunkTankmenConversion", 
    "showPersonalCase", 
    "showRecruitWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.barracks_view.BARRACKS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOCATION_FILTERS", 
    "LOCATION_FILTER_BARRACKS", 
    "LOCATION_FILTER_BARRACKS_AND_TANKS", 
    "LOCATION_FILTER_DISMISSED", 
    "LOCATION_FILTER_NOT_RECRUITED", 
    "LOCATION_FILTER_TANKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksView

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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__fillCardList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__initFilterPanelWidget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onBerthsPricesChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onClickBuyBerth

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onFilterStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onJunkTankmanChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewRecruits

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewTankmanHovered

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onPlayTankmanVoiceover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onResetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onRetireUndertrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanDismiss

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanRecruit

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBerthsCountUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBufferUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__refreshRecruitsForVisit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__showHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

### gui.impl.lobby.crew.barracks_view.BarracksView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._onVehicleLockChanged

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

### gui.impl.lobby.crew.barracks_view.BarracksView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

### gui.impl.lobby.crew.barracks_view.BarracksView._updateJunkTankmenBtn

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView", 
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

### gui.impl.lobby.crew.barracks_view.BarracksView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "berthsAmount", 
    "getBerthsAmountType", 
    "getHasFilters", 
    "getHasUndertrainedCrewMembers", 
    "getIsBannerVisible", 
    "getIsBerthsOnSale", 
    "getIsCleanButtonEnabled", 
    "getItemsAmount", 
    "getItemsOffset", 
    "getTankmanList", 
    "getTankmanListType", 
    "onBuyBerth", 
    "onLoadCards", 
    "onNewTankmanHovered", 
    "onPlayTankmanVoiceover", 
    "onResetFilters", 
    "onRetireUndertrained", 
    "onTankmanDismiss", 
    "onTankmanRecruit", 
    "onTankmanRestore", 
    "onTankmanSelected", 
    "setHasFilters", 
    "setHasUndertrainedCrewMembers", 
    "setIsBannerVisible", 
    "setIsBerthsOnSale", 
    "setIsCleanButtonEnabled", 
    "setItemsAmount", 
    "setItemsOffset", 
    "setTankmanList", 
    "showHangar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.berthsAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getBerthsAmountType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasUndertrainedCrewMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBannerVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBerthsOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsCleanButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasUndertrainedCrewMembers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBannerVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBerthsOnSale

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsCleanButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsOffset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setTankmanList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/barracks_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView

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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruitCard

- Kind: method
- Signature: (self, cardsList, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruits

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmanCard

- Kind: method
- Signature: (self, cardsList, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmen

- Kind: method
- Signature: (self, cardsList, limit, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillVisibleCards

- Kind: method
- Signature: (self, cardsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._filterState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onLoadCards

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onPlayVoiceover

- Kind: method
- Signature: (self, recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmanRestore

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmenBufferUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._recruitsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._tankmenProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView", 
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

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BunksConfirmDiscountTooltip__bunksCount", 
    "_BunksConfirmDiscountTooltip__isEnough", 
    "_BunksConfirmDiscountTooltip__newCost", 
    "_BunksConfirmDiscountTooltip__oldCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/bunks_confirm_discount_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip"
}

### gui.impl.lobby.crew.barracks_view.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider._onProviderDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.initialItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.itemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.reinit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CrewBannerWidget__onFill", 
    "_CrewBannerWidget__onReset", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "fillModel", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onFill

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget", 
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

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onReset

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget", 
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

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_banner_widget.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget.fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_banner_widget.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.barracks_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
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

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.applyStateToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.hasAppliedFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.refreshAmountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateAmountInfo

- Kind: method
- Signature: (self, filteredAmount, totalAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filteredAmount", 
      "totalAmount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateFilterToggleCounter

- Kind: method
- Signature: (self, filterId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterId", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateHasDiscountAlert

- Kind: method
- Signature: (self, hasDiscountAlert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasDiscountAlert"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updatePopoverGroupSettings

- Kind: method
- Signature: (self, popoverGroupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "popoverGroupSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.FilterState._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterState._reinitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterState.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.FilterState.searchString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

### gui.impl.lobby.crew.barracks_view.FilterState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

### gui.impl.lobby.crew.barracks_view.FilterState.update

- Kind: method
- Signature: (self, groupID, fieldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "fieldID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.barracks_view.ICrewController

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

### gui.impl.lobby.crew.barracks_view.ICrewController.getWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ICrewController", 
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

### gui.impl.lobby.crew.barracks_view.ICrewController.setWidgetData

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ICrewController", 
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

### gui.impl.lobby.crew.barracks_view.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

### gui.impl.lobby.crew.barracks_view.IItemsCache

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

### gui.impl.lobby.crew.barracks_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

### gui.impl.lobby.crew.barracks_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache", 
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

### gui.impl.lobby.crew.barracks_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache", 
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

### gui.impl.lobby.crew.barracks_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

### gui.impl.lobby.crew.barracks_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache", 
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

### gui.impl.lobby.crew.barracks_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache", 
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

### gui.impl.lobby.crew.barracks_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

### gui.impl.lobby.crew.barracks_view.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.barracks_view.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.barracks_view.Persistor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Persistor__storableState", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.barracks_view.Persistor._Persistor__storableState

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.Persistor.load

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.Persistor.save

- Kind: method
- Signature: (self, stateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateDict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/state.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNations", 
    "_getFilterByRoles", 
    "_getFiltersList", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "newItemsCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider.newItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/retire_undertrained_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip"
}

### gui.impl.lobby.crew.barracks_view.SEARCH_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.barracks_view.TankmanKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "RECRUIT", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.barracks_view.TankmanModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_initialize", 
    "getCardState", 
    "getDisableIcon", 
    "getDisableReason", 
    "getFullUserName", 
    "getHasPostProgression", 
    "getHasRolePenalty", 
    "getHasVoiceover", 
    "getIconName", 
    "getIsInSkin", 
    "getIsMainActionDisabled", 
    "getIsNew", 
    "getLastSkillLevel", 
    "getLocation", 
    "getNation", 
    "getRecruitGlowImage", 
    "getRecruitID", 
    "getRole", 
    "getSkillsType", 
    "getTankmanID", 
    "getTankmanKind", 
    "getTankmanVehicleInfoType", 
    "getTimeToDismiss", 
    "getVehicleInfoType", 
    "setCardState", 
    "setDisableIcon", 
    "setDisableReason", 
    "setFullUserName", 
    "setHasPostProgression", 
    "setHasRolePenalty", 
    "setHasVoiceover", 
    "setIconName", 
    "setIsInSkin", 
    "setIsMainActionDisabled", 
    "setIsNew", 
    "setLastSkillLevel", 
    "setLocation", 
    "setNation", 
    "setRecruitGlowImage", 
    "setRecruitID", 
    "setRole", 
    "setTankmanID", 
    "setTankmanKind", 
    "setTimeToDismiss", 
    "skills", 
    "tankmanVehicleInfo", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.barracks_view.TankmanModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getCardState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getFullUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasRolePenalty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasVoiceover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsInSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsMainActionDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getLastSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getLocation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitGlowImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTimeToDismiss

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setCardState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setFullUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasPostProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasRolePenalty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasVoiceover

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsInSkin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsMainActionDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setLastSkillLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setLocation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitGlowImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTimeToDismiss

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tankman_model.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.tankmanVehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

### gui.impl.lobby.crew.barracks_view.TankmanModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_TankmenDataProvider__applyFilters", 
    "_getConditionSortCriteria", 
    "_getDismissedTankmen", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNationCriteria", 
    "_getFilterByTankmanRoleCriteria", 
    "_getFilterByVehicleCDCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInventoryTankmen", 
    "_getSearchCriteria", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "tankmenInBarracksCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._TankmenDataProvider__applyFilters

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByNationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByTankmanRoleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleCDCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleGradeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTierCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInventoryTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "initial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._locationStateKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider.reinit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.barracks_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

### gui.impl.lobby.crew.barracks_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

### gui.impl.lobby.crew.barracks_view.args2params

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

### gui.impl.lobby.crew.barracks_view.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.crew.barracks_view.getBethsSlotsCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.getNationSettings

- Kind: function
- Signature: (customTooltipBody=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customTooltipBody"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.getTankmanKindSettings

- Kind: function
- Signature: (labelResId=0, options=, dismissedTooltipTargetId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "labelResId", 
      "options", 
      "dismissedTooltipTargetId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.getTankmanRoleSettings

- Kind: function
- Signature: (hasDiscount=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hasDiscount"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.getVehicleGradeSettings

- Kind: function
- Signature: (options=, withLocation=False, labelResId=77620, tooltipDynAccessor=ResAccessor(resId=77655, path=R.strings.crew.filter.tooltip.vehicleGrade))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "options", 
      "withLocation", 
      "labelResId", 
      "tooltipDynAccessor"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "77620", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.getVehicleTierSettings

- Kind: function
- Signature: (labelResId=77617)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "labelResId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "77617"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.getVehicleTypeSettings

- Kind: function
- Signature: (labelResId=77613, customTooltipBody=77652)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "labelResId", 
      "customTooltipBody"
    ], 
    "code_flags": 67, 
    "defaults": [
      "77613", 
      "77652"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/__init__.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.setRecruitTankmanModel

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.setTankmanModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tm", 
      "tman", 
      "tmanNativeVeh", 
      "tmanVeh"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.setTmanSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "sm", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "fillBonusSkills", 
      "isRecruit", 
      "compVeh", 
      "customCrewName"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.showJunkTankmenConversion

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.showPersonalCase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankmanInvID", 
      "tabId", 
      "previousViewID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "67367", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.barracks_view.showRecruitWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.barracks_view.wg_async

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

### gui.impl.lobby.crew.barracks_view.wg_await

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

- gui.impl.lobby.crew.barracks_view.BARRACKS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getBerthsAmountType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBannerVisible (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBerthsOnSale (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsCleanButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanListType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBannerVisible (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBerthsOnSale (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsCleanButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksViewModel.setTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BarracksViewModel.berthsAmount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__fillCardList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__initFilterPanelWidget (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onBerthsPricesChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onClickBuyBerth (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onJunkTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewTankmanHovered (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onPlayTankmanVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onRetireUndertrained (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanRecruit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBerthsCountUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__refreshRecruitsForVisit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__showHangar (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView._updateJunkTankmenBtn (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BarracksView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BarracksView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BarracksView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BarracksView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BarracksView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView — INHERITS → gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView — INHERITS → gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onFill (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onReset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CrewBannerWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.CrewBannerWidget.fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.CrewBannerWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.Currency — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Currency — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Currency — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterPanelType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterState — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ICrewController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ICrewController.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ICrewController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ICrewController.setWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ICrewController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Persistor — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Persistor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByNations (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByRoles (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.RecruitsDataProvider.newItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmanKind — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getCardState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableIcon (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getFullUserName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getHasRolePenalty (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getIsInSkin (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getIsMainActionDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getLastSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getLocation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitGlowImage (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getRole (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanKind (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getTimeToDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setCardState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableIcon (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setFullUserName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setHasRolePenalty (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setIsInSkin (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setIsMainActionDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setLastSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setLocation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitGlowImage (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setRole (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanKind (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmanModel.setTimeToDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.TankmanModel.skills (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.TankmanModel.tankmanVehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmanModel — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.TankmanModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmanModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._TankmenDataProvider__applyFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByNationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleCDCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.TankmenDataProvider.tankmenInBarracksCount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.TankmenDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.barracks_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.barracks_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.barracks_view — IMPORTS → gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:32Z | runtime_introspection | Read-only REPL inventory: 325 symbols and 312 relationships.
