# gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder runtime API

- Module: gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:58Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BuyPriceModelBuilder", 
    "Currency", 
    "EasyTankEquipBuyPriceModelBuilder", 
    "typing"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCurrencyIterator"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder.EasyTankEquipBuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.BuyPriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_buy_price_builder — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:43Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
- 2026-12-13T12:23:58Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
