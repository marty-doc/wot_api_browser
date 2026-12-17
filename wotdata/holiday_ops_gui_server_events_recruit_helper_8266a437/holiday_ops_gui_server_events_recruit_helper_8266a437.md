# holiday_ops.gui.server_events.recruit_helper runtime API

- Module: holiday_ops.gui.server_events.recruit_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:09Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### holiday_ops.gui.server_events.recruit_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_HO_GIRL", 
    "ENDLESS_TOKEN_TIME", 
    "HOTokenRecruitInfo", 
    "HO_SOURCE_GROUP", 
    "R", 
    "RES_ICONS", 
    "YEARS_INFO", 
    "_DefaultHOGirlInfo", 
    "_ObtainedHOGirlInfo", 
    "_TokenRecruitInfo", 
    "_getDefaultHOGirl", 
    "_getObtainedHOGirl", 
    "absolute_import", 
    "backport", 
    "getHORecruitInfo", 
    "getRecruitInfo", 
    "tankmen"
  ]
}

### holiday_ops.gui.server_events.recruit_helper.DEFAULT_HO_GIRL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.recruit_helper.ENDLESS_TOKEN_TIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.long"
}

### holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSpecialIcon"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._TokenRecruitInfo"
  ]
}

### holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo.getSpecialIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.HO_SOURCE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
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

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFullUserName", 
    "getSpecialIcon"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo"
  ]
}

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getFullUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getSpecialIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._ObtainedHOGirlInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo"
  ]
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TokenRecruitInfo__freeSkills", 
    "_TokenRecruitInfo__parseTankmanData", 
    "_getCrewCustomName", 
    "_getFreeSkillsForDescr", 
    "_getSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getFullUserNameByNation", 
    "getHowToGetInfo", 
    "getIconByNation", 
    "getLabel"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._getDefaultHOGirl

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper._getObtainedHOGirl

- Kind: function
- Signature: (tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.getHORecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.recruit_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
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

- holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo — INHERITS → gui.server_events.recruit_helper._TokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterNation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLevelIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMapPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getResource (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getFullUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo — INHERITS → holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._ObtainedHOGirlInfo — INHERITS → holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getEventName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo — INHERITS → gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.server_events.recruit_helper — IMPORTS → items.tankmen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:09Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 128 relationships.
