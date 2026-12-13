# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:24Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "OFFER_CHANGED_EVENT", 
    "R", 
    "RES_ICONS", 
    "VEHICLE_PREVIEW", 
    "VehiclePreviewBrowseTab", 
    "VehiclePreviewBrowseTabMeta", 
    "_MAX_LENGTH_FULL_DESCRIPTION_NO_KPI", 
    "_MAX_LENGTH_FULL_DESCRIPTION_WITH_KPI", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "icons", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.OFFER_CHANGED_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getBackBtnLabel

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferLabel

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferName

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclePreviewBrowseTab__isFrontlineCreditsOffer", 
    "_VehiclePreviewBrowseTab__onOfferChanged", 
    "_dispose", 
    "_populate", 
    "_update", 
    "itemsCache", 
    "onDisclaimerClick", 
    "setActiveOffer", 
    "setActiveState", 
    "setHeroTank", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBrowseTabMeta.VehiclePreviewBrowseTabMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__isFrontlineCreditsOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.onDisclaimerClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveOffer

- Kind: method
- Signature: (self, offer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setHeroTank

- Kind: method
- Signature: (self, isHeroTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "onDisclaimerClick", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.onDisclaimerClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._MAX_LENGTH_FULL_DESCRIPTION_NO_KPI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._MAX_LENGTH_FULL_DESCRIPTION_WITH_KPI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.onDisclaimerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__isFrontlineCreditsOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.onDisclaimerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewBrowseTabMeta.VehiclePreviewBrowseTabMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:24Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 136 relationships.
