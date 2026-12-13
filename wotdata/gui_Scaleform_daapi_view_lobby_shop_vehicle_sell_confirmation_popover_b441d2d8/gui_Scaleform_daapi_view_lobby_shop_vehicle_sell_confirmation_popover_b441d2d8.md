# gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:46Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "STORE", 
    "ShopEvent", 
    "VehicleSellConfirmationPopover", 
    "VehicleSellConfirmationPopoverMeta", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "logging", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CONGRATULATIONANIM_BACKLABEL", 
    "CONGRATULATIONANIM_BUYINGLABEL", 
    "CONGRATULATIONANIM_COLLECTIBLELABEL", 
    "CONGRATULATIONANIM_CONFIRMLABEL", 
    "CONGRATULATIONANIM_DESCRIPTIONLABEL_STYLE", 
    "CONGRATULATIONANIM_RESTORELABEL", 
    "CONGRATULATIONANIM_SHOWPREVIEWBTNLABEL", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT30DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT3DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT7DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTALLDAYS_ENUM", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTANY", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTUNLIM", 
    "RENTALTERMSELECTIONPOPOVER_TITLELABEL", 
    "SELLCONFIRMATIONPOPOVER_PRICELABEL", 
    "SELLCONFIRMATIONPOPOVER_TITLELABEL", 
    "getRentTermDays"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE.getRentTermDays

- Kind: method
- Signature: (cls, days)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.ShopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIRM_TRADE_IN", 
    "SELECT_RENT_TERM", 
    "SHOP_ACTIVATED", 
    "SHOP_DATA_UNAVAILABLE", 
    "SHOP_DEACTIVATED", 
    "SHOP_ON_TIMER"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover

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

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover.confirmTradeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "confirmTradeIn"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta.confirmTradeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover._ms

- Kind: function
- Signature: (key, *args, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE.getRentTermDays (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.STORE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.ShopEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta.confirmTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover._VehicleSellConfirmationPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover.confirmTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover.VehicleSellConfirmationPopover — INHERITS → gui.Scaleform.daapi.view.meta.VehicleSellConfirmationPopoverMeta.VehicleSellConfirmationPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:46Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 24 relationships.
