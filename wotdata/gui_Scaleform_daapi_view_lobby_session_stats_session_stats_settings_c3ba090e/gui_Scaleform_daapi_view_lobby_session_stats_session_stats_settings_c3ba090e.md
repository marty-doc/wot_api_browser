# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings runtime API

- Module: gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:44Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Event", 
    "MAX_STATS", 
    "R", 
    "RES_ICONS", 
    "SESSION_STATS", 
    "SessionStatsSettings", 
    "SessionStatsSettingsController", 
    "SessionStatsSettingsMeta", 
    "_COMMON_BLOCK", 
    "_ECONOMIC_BLOCK_VIEW", 
    "_EFFICIENCY_BLOCK", 
    "absolute_import", 
    "backport", 
    "makeTooltip", 
    "text_styles", 
    "toIntegral"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.MAX_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getAccountEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getCommonBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getEconomicBlockView

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getVehiclesEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettings__getBattlesBlock", 
    "_SessionStatsSettings__getCommonBlocks", 
    "_SessionStatsSettings__getControlsData", 
    "_SessionStatsSettings__getEconomicsBlock", 
    "_SessionStatsSettings__getHeader", 
    "_SessionStatsSettings__setBattleSettingsStatus", 
    "_SessionStatsSettings__setSettings", 
    "_dispose", 
    "_populate", 
    "onClickApplyBtn", 
    "onClickBackBtn", 
    "onClickResetBtn", 
    "onSettingsInputChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getBattlesBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getCommonBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getControlsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickApplyBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickBackBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickResetBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onSettingsInputChanged

- Kind: method
- Signature: (self, identifier, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettingsController__updateSettingsCache", 
    "getDefaultSettings", 
    "getSettings", 
    "itemsCache", 
    "setCurrentTab", 
    "setDefaultSettings", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "validateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.getDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setCurrentTab

- Kind: method
- Signature: (self, currentTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.validateSettings

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setBattleSettingsStatusS", 
    "as_setControlsStateS", 
    "as_setDataS", 
    "onClickApplyBtn", 
    "onClickBackBtn", 
    "onClickResetBtn", 
    "onSettingsInputChanged"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setBattleSettingsStatusS

- Kind: method
- Signature: (self, value, showWarning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setControlsStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickApplyBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickBackBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickResetBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onSettingsInputChanged

- Kind: method
- Signature: (self, identifier, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.toIntegral

- Kind: function
- Signature: (value)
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

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SESSION_STATS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setBattleSettingsStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setControlsStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickApplyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickBackBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta.onSettingsInputChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettingsMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getBattlesBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getCommonBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getControlsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._SessionStatsSettings__setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickApplyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickBackBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings.onSettingsInputChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings.SessionStatsSettings — INHERITS → gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:44Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 141 relationships.
