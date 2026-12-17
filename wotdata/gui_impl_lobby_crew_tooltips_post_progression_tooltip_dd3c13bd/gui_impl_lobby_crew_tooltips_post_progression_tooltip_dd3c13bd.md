# gui.impl.lobby.crew.tooltips.post_progression_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.post_progression_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:07Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.post_progression_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "PostProgressionTooltip", 
    "PostProgressionTooltipModel", 
    "R", 
    "REQ_CRITERIA", 
    "ViewImpl", 
    "ViewSettings", 
    "crewBooksViewedCache", 
    "dependency", 
    "first"
  ]
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_itemsCache", 
    "_onLoading", 
    "_tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/post_progression_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/post_progression_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBookXp", 
    "getHasWarning", 
    "getProgressCurrent", 
    "getProgressMax", 
    "setBookXp", 
    "setHasWarning", 
    "setProgressCurrent", 
    "setProgressMax"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getBookXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getHasWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setBookXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setHasWarning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressMax

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/post_progression_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA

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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings", 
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

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.crewBooksViewedCache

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
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- gui.impl.lobby.crew.tooltips.post_progression_tooltip.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getBookXp (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getHasWarning (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressCurrent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressMax (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setBookXp (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setHasWarning (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressCurrent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressMax (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.post_progression_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:07Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.
