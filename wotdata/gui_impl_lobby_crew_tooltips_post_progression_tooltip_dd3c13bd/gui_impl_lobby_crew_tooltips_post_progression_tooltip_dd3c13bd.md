# gui.impl.lobby.crew.tooltips.post_progression_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.post_progression_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:43Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.post_progression_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 55, 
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
  "attribute_count": 12, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.IItemsCache"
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
  "attribute_count": 14, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltip"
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
  "attribute_count": 13, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getBookXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getHasWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.getProgressMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setBookXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setHasWarning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel.setProgressMax

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.PostProgressionTooltipModel"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "gui.impl.lobby.crew.tooltips.post_progression_tooltip.ViewSettings"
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
  "callable": true
}

### gui.impl.lobby.crew.tooltips.post_progression_tooltip.first

- Kind: function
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

- 2026-12-12T22:57:11Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.
