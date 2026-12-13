# gui.shared.formatters.icons runtime API

- Module: gui.shared.formatters.icons
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:01Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.shared.formatters.icons

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "COMPONENTS", 
    "Currency", 
    "R", 
    "_IMG_TAG_TPL", 
    "_getIcon", 
    "absolute_import", 
    "actionBlue", 
    "actionRed", 
    "alert", 
    "alertBig", 
    "arrow", 
    "attention", 
    "awardList", 
    "backport", 
    "bpcoin", 
    "bpcoinBig", 
    "check", 
    "checkmark", 
    "clock", 
    "clockGold", 
    "credits", 
    "creditsBig", 
    "creditsExtraBig", 
    "crystal", 
    "crystalBig", 
    "crystalExtraBig", 
    "demountKit", 
    "divisor", 
    "doubleCheckmark", 
    "envelop", 
    "equipCoin", 
    "eventCoin", 
    "eventCoinBig", 
    "freeXP", 
    "freeXPExtraBig", 
    "getAbsoluteUrl", 
    "getRoleIcon", 
    "gold", 
    "goldBig", 
    "goldExtraBig", 
    "inProgress", 
    "info", 
    "lightning", 
    "makeHtmlString", 
    "makeImageTag", 
    "markerBlocked", 
    "noSeason", 
    "notAvailable", 
    "notAvailableRed", 
    "nut", 
    "nutStat", 
    "premiumIgrBig", 
    "premiumIgrSmall", 
    "quest", 
    "serverAlert", 
    "serverBlockerIcon", 
    "starYellow", 
    "swords", 
    "webLink", 
    "wotPlus", 
    "xp", 
    "xpCost", 
    "xpCostBig"
  ]
}

### gui.shared.formatters.icons.COMPONENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 141, 
  "attribute_names": [
    "ACTION_BG_TOTAL", 
    "ACTION_PRICE_BG_SIMPLE", 
    "ALERT_ICON", 
    "ARROW_DISABLE", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BACK_GHOST", 
    "BACK_MAIN", 
    "BACK_PRIMARY", 
    "BACK_PRIMARY_GOLD", 
    "BACK_PRIMARY_GREEN", 
    "BACK_PRIMARY_RED", 
    "BACK_SECONDARY", 
    "BACK_TEXTFIELD", 
    "BOTTON_BACK_ARROW", 
    "BOTTON_BACK_SHINE", 
    "BUTTON_BACK_SHINE_FLIPPED", 
    "BUTTON_SLOT_ACTIVE", 
    "BUTTON_SLOT_DISABLED", 
    "BUTTON_SLOT_NORMAL", 
    "CHECKBOX_DISABLE", 
    "CHECKBOX_HOVER", 
    "CHECKBOX_L", 
    "CHECKBOX_L_GREEN", 
    "CHECKBOX_M", 
    "CHECKBOX_M_GREEN", 
    "CHECKBOX_S", 
    "CHECKBOX_SELECTION", 
    "CHECKBOX_S_GREEN", 
    "CHECKBOX_UP", 
    "CHECKBOX_XL", 
    "CHECKBOX_XL_GREEN", 
    "CLOSE_BTN_ICON", 
    "CM_ACCEPT_INVITATION", 
    "CM_ADD_TO_BLACKLIST", 
    "CM_ADD_TO_FRIENDS", 
    "CM_ADD_TO_SQUAD", 
    "CM_ARROW_DD", 
    "CM_COMMEND_BACK", 
    "CM_COMMEND_FIRST", 
    "CM_DISABLE_COMMUNICATIONS", 
    "CM_DISABLE_VOICE", 
    "CM_ENABLE_COMMUNICATIONS", 
    "CM_ENABLE_VOICE", 
    "CM_IN_SQUAD", 
    "CM_ITEM_ARROW_DOWN", 
    "CM_ITEM_ARROW_RIGHT", 
    "CM_ITEM_DISABLED", 
    "CM_ITEM_OVER", 
    "CM_ITEM_SUB_CIRCLE", 
    "CM_MENU_BACK", 
    "CM_MUTUAL_COMMENDATION", 
    "CM_OK_ICON", 
    "CM_OUTGOING_COMMENDATION", 
    "CM_REJECT_INVITATION", 
    "CM_REMOVE_FROM_BLACKLIST", 
    "CM_REMOVE_FROM_FRIENDS", 
    "CM_SEPARATE_BG", 
    "CM_SUB_CIRCLE", 
    "CM_SUB_ITEM_BG", 
    "CREDITS_ICON_1", 
    "CREDITS_ICON_2", 
    "CRYSTAL_16X16", 
    "DARK_GOLD_BACK", 
    "DROP_DOWN_BG", 
    "FILTER_ARROW", 
    "FLAG_JAPAN", 
    "FREE_XP_ICON_1", 
    "FREE_XP_ICON_2", 
    "GOLD_ICON_1", 
    "GOLD_ICON_2", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "ICON_ARROW_DOWN_BIG", 
    "ICON_ARROW_DOWN_SMALL", 
    "ICON_BUTTON_SETTINGS_093", 
    "ICON_CHECKED", 
    "ICON_CHECKED_L", 
    "ICON_CHECKED_L_GREEN", 
    "ICON_CHECKED_M", 
    "ICON_CHECKED_M_GREEN", 
    "ICON_CHECKED_S", 
    "ICON_CHECKED_S_GREEN", 
    "ICON_CHECKED_XL", 
    "ICON_CHECKED_XL_GREEN", 
    "ICON_FLAG_JAPAN_28X16", 
    "ICON_LOADING", 
    "ICON_SELECTED_OFF", 
    "ICON_SELECTED_ON", 
    "INDICATOR_ALERT", 
    "INDICATOR_DOWN", 
    "INDICATOR_ERROR", 
    "INDICATOR_FOCUS", 
    "INDICATOR_HOVER", 
    "INDICATOR_OVER", 
    "INDICATOR_SELECTED", 
    "INDICATOR_SELECTED_BOX", 
    "INDICATOR_SELECTED_GREEN", 
    "INDICATOR_TOGGLE", 
    "INPUT_ALERT", 
    "ITEM_ACTIVE_ARROW", 
    "ITEM_ACTIVE_ARROW_DOWN", 
    "ITEM_ACTIVE_BACKGROUND", 
    "ITEM_ACTIVE_HIGHLIGHT", 
    "ITEM_ACTIVE_SHINE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "LIP_MID", 
    "MAIL_ICON", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "NEW_ANCHOR_BUBBLE_X05", 
    "NEW_ANCHOR_TEXT_BUBBLE_X05", 
    "NEW_ANCHOR_TEXT_BUBBLE_X1", 
    "NEW_ANCHOR_TEXT_BUBBLE_X2", 
    "ORANGE_BIG_NORMAL", 
    "PASS_ICON", 
    "PIC_GREY_SHINE_HOVER", 
    "PIC_RED_SHINE_HOVER", 
    "PLUS_SMALL", 
    "POPOVER_ARROW_LEFT", 
    "POPOVER_ARROW_UP", 
    "POPOVER_BG", 
    "SEARCH_ICON", 
    "SEPARATOR", 
    "SPG", 
    "SPG_ELITE", 
    "STROKE", 
    "TAB_FLAGS_USSA", 
    "TEXTFIELD_BG", 
    "TEXT_BTN_STROKE", 
    "TOOLTIP_BACKGROUND", 
    "TOOL_TIP_SEPARATOR", 
    "TOP_BALANCE_BG", 
    "XP_COST_ICON_BIG", 
    "XP_DISCOUNT_BG_SIMPLE", 
    "XP_ICON_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.icons.Currency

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

### gui.shared.formatters.icons.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

### gui.shared.formatters.icons.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

### gui.shared.formatters.icons.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.icons.Currency"
}

### gui.shared.formatters.icons._IMG_TAG_TPL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.formatters.icons._getIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.actionBlue

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.actionRed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.alert

- Kind: function
- Signature: (vspace=-4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.alertBig

- Kind: function
- Signature: (vspace=-6)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.arrow

- Kind: function
- Signature: (vspace=-5)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.attention

- Kind: function
- Signature: (vspace=-3)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.awardList

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.bpcoin

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.bpcoinBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.check

- Kind: function
- Signature: (vspace=-6, hspace=-6)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.checkmark

- Kind: function
- Signature: (vspace=-4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.clock

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.clockGold

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.credits

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.creditsBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.creditsExtraBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.crystal

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.crystalBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.crystalExtraBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.demountKit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.divisor

- Kind: function
- Signature: (vspace=-7)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.doubleCheckmark

- Kind: function
- Signature: (vspace=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.envelop

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.equipCoin

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.eventCoin

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.eventCoinBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.freeXP

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.freeXPExtraBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.getAbsoluteUrl

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.getRoleIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.gold

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.goldBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.goldExtraBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.inProgress

- Kind: function
- Signature: (vspace=-2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.info

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.lightning

- Kind: function
- Signature: (vSpace=-4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.makeImageTag

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.markerBlocked

- Kind: function
- Signature: (vspace=-2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.noSeason

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.notAvailable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.notAvailableRed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.nut

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.nutStat

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.premiumIgrBig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.premiumIgrSmall

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.quest

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.serverAlert

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.serverBlockerIcon

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.starYellow

- Kind: function
- Signature: (vspace=-4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.swords

- Kind: function
- Signature: (vspace=-4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.webLink

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.wotPlus

- Kind: function
- Signature: (vspace=-3)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.xp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.xpCost

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.icons.xpCostBig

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

- gui.shared.formatters.icons.COMPONENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.icons.Currency — DECLARES_METHOD → gui.shared.formatters.icons.Currency.convertExternal (Runtime class dictionary)
- gui.shared.formatters.icons.Currency — DECLARES_METHOD → gui.shared.formatters.icons.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.formatters.icons.Currency — DECLARES_METHOD → gui.shared.formatters.icons.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.formatters.icons.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.formatters.icons — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:01Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 6 relationships.
