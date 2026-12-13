# gui.Scaleform.daapi.view.lobby.shop runtime API

- Module: gui.Scaleform.daapi.view.lobby.shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:46Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PackageBusinessHandler", 
    "RentalTermSelectionPopover", 
    "SHOP_ALIASES", 
    "ScopeTemplates", 
    "ShopPackageBusinessHandler", 
    "VehicleSellConfirmationPopover", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "rental_term_selection_popover", 
    "vehicle_sell_confirmation_popover"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RentalTermSelectionPopover__getInitialVO", 
    "_RentalTermSelectionPopover__onItemCacheSyncCompleted", 
    "_populate", 
    "itemsCache", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover.selectTerm

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.SHOP_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RENTAL_TERM_SELECTION_POPOVER_ALIAS", 
    "VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.ShopPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleSellConfirmationPopover__getInitialVO", 
    "_populate", 
    "confirmTradeIn", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSellConfirmationPopoverMeta.VehicleSellConfirmationPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover.confirmTradeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.getViewSettings

- Kind: function
- Signature: ()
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

- gui.Scaleform.daapi.view.lobby.shop.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.RentalTermSelectionPopover — INHERITS → gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.SHOP_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.ShopPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover.confirmTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.VehicleSellConfirmationPopover — INHERITS → gui.Scaleform.daapi.view.meta.VehicleSellConfirmationPopoverMeta.VehicleSellConfirmationPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop — IMPORTS → gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop — IMPORTS → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:46Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.
