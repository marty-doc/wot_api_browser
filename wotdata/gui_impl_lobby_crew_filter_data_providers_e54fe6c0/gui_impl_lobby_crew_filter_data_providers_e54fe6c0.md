# gui.impl.lobby.crew.filter.data_providers runtime API

- Module: gui.impl.lobby.crew.filter.data_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:56Z
- Symbols: 300
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.filter.data_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "CompoundDataProvider", 
    "CrewSkinsDataProvider", 
    "DocumentsDataProvider", 
    "Event", 
    "FilterableItemsDataProvider", 
    "GRADE_ELITE", 
    "GRADE_PREMIUM", 
    "GRADE_PRIMARY", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_NATIONS_ORDER_INDICES", 
    "IItemsCache", 
    "JunkTankmenDataProvider", 
    "MAX_VEHICLE_LEVEL", 
    "MentorDataProvider", 
    "Optional", 
    "OrderedDict", 
    "REQ_CRITERIA", 
    "RecruitsChangeDataProvider", 
    "RecruitsDataProvider", 
    "RequestCriteria", 
    "SortHeap", 
    "Tankman", 
    "TankmanLocation", 
    "TankmenChangeDataProvider", 
    "TankmenDataProvider", 
    "ToggleGroupType", 
    "VEHICLE_LOCATION_IN_HANGAR", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VehiclesDataProvider", 
    "_BonusSkillsMixin", 
    "_ItemCallProxy", 
    "_RecruitBonusSkillsWrapper", 
    "_TankmanBonusSkillsWrapper", 
    "_TankmenSortCriteriaMixin", 
    "checkForTags", 
    "crew_junk_convert_helper", 
    "dependency", 
    "getDocGroupValues", 
    "getFullUserName", 
    "getRentCriteria", 
    "namedtuple", 
    "nations", 
    "operator", 
    "random", 
    "recruit_helper", 
    "tankmen"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider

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

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider._onProviderDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.initialItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.itemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.reinit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByPersonalDataTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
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
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._removeCurrentItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Document", 
    "_getConditionSortCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_removeCurrentItemCriteria", 
    "reinit", 
    "tankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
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
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._removeCurrentItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterCriteria", 
    "_getFilteredItems", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_sort", 
    "initialItemsCount", 
    "items", 
    "itemsCache", 
    "itemsCount", 
    "reinit", 
    "update", 
    "updateRoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilteredItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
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
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._sort

- Kind: method
- Signature: (self, filteredItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filteredItems"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.initialItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.itemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.reinit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.updateRoot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.GRADE_ELITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.data_providers.GRADE_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.data_providers.GRADE_PRIMARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.data_providers.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache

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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache", 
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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache", 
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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache", 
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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache", 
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

### gui.impl.lobby.crew.filter.data_providers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.IItemsCache"
}

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFilterByInBarracksCriteria", 
    "_getFilterByIsJunkCriteria", 
    "_getFiltersList", 
    "_itemsGetter"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByInBarracksCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByIsJunkCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider", 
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
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MentorDataProvider__nation", 
    "_MentorDataProvider__tankmanID", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider", 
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
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._locationStateKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.MentorDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.MentorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.OrderedDict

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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.OrderedDict", 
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

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RecruitsChangeDataProvider__role", 
    "_RecruitsChangeDataProvider__tankman", 
    "_RecruitsChangeDataProvider__vehicle", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider", 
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
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "role", 
      "bonusRoles"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider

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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider.newItemsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria"
}

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getSortedList", 
    "pop", 
    "push", 
    "rebuild", 
    "remove", 
    "updateRoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.getSortedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.push

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.rebuild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.SortHeap.updateRoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.SortHeap", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "criteria", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>", 
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/sort_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.Tankman"
}

### gui.impl.lobby.crew.filter.data_providers.TankmanLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TankmenChangeDataProvider__reorderRoles", 
    "_TankmenChangeDataProvider__role", 
    "_TankmenChangeDataProvider__rolesOrder", 
    "_TankmenChangeDataProvider__tankman", 
    "_TankmenChangeDataProvider__vehicle", 
    "_getFilterByLocationCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles

- Kind: method
- Signature: (self, requiredRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requiredRole"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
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
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._locationStateKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "role", 
      "bonusRoles"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider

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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._TankmenDataProvider__applyFilters

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByNationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByTankmanRoleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleCDCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleGradeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTierCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInventoryTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._locationStateKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.reinit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider", 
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

### gui.impl.lobby.crew.filter.data_providers.ToggleGroupType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.VEHICLE_LOCATION_IN_HANGAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.filter.data_providers.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleLocationCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "items", 
    "reinit", 
    "tankman", 
    "updateRoot", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getConditionSortCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleGradeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleLocationCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTierCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTypeCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFiltersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._itemsGetter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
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
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankman", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.updateRoot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider"
}

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getWrapper", 
    "items", 
    "reinit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin._getWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.reinit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "role", 
      "bonusRoles"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers._ItemCallProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers._ItemCallProxy._proxy

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFakeTankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy"
  ]
}

### gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper.getFakeTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "bonusSkills"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._ItemCallProxy"
  ]
}

### gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper"
}

### gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSortKeyCriteria"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin._getSortKeyCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/filter/data_providers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.getDocGroupValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tankman", 
      "config", 
      "listGetter", 
      "valueGetter", 
      "sortNeeded"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.getFullUserName

- Kind: function
- Signature: (nationID, firstNameID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "firstNameID", 
      "lastNameID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.getRentCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/utils.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.filter.data_providers.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.CompoundDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFilterByPersonalDataTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.CrewSkinsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider._removeCurrentItemCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.DocumentsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.Event — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFilteredItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider._sort (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByInBarracksCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFilterByIsJunkCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.JunkTankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.MentorDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.MentorDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByNations (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFilterByRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider.newItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.getSortedList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.pop (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.push (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.rebuild (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.remove (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.SortHeap.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.SortHeap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmanLocation — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenChangeDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._TankmenDataProvider__applyFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByNationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleCDCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider.tankmenInBarracksCount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.ToggleGroupType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers.VehiclesDataProvider — INHERITS → gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.items (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._ItemCallProxy — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._ItemCallProxy._proxy (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._ItemCallProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper.getFakeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._RecruitBonusSkillsWrapper — INHERITS → gui.impl.lobby.crew.filter.data_providers._ItemCallProxy (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper — DECLARES_PROPERTY → gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.filter.data_providers._TankmanBonusSkillsWrapper — INHERITS → gui.impl.lobby.crew.filter.data_providers._ItemCallProxy (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin — DECLARES_METHOD → gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → items.crew_junk_convert_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → nations (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → operator (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.data_providers — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:56Z | runtime_introspection | Read-only REPL inventory: 300 symbols and 301 relationships.
