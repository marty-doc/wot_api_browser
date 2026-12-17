# AccountCommands runtime API

- Module: AccountCommands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:36Z
- Symbols: 290
- Resources: 0

## Runtime symbols

### AccountCommands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 292, 
  "attribute_names": [
    "BUY_VEHICLE_FLAG", 
    "CLAIM_REWARD_FOR_POST_PROGRESSION", 
    "CMD_ACTIVATE_CLAN_BOOSTER", 
    "CMD_ACTIVATE_GOODIE", 
    "CMD_ACTIVATE_POTAPOV_BRANCHES", 
    "CMD_ACTIVATE_RENEWABLE_SUB_DEV", 
    "CMD_ADD_ALL_UNIQUE_TMEN", 
    "CMD_ADD_BATTLE_PASS_POINTS", 
    "CMD_ADD_CREW_BOOK", 
    "CMD_ADD_CUSTOMIZATION_ITEM", 
    "CMD_ADD_EQUIPMENT", 
    "CMD_ADD_EXPIRING_GOODIE", 
    "CMD_ADD_FREE_AWARD_LISTS", 
    "CMD_ADD_GOODIE", 
    "CMD_ADD_INT_USER_SETTINGS", 
    "CMD_ADD_MENTORING_LICENSE", 
    "CMD_ADD_PERK_TO_BATTLE", 
    "CMD_ADD_TMAN_XP", 
    "CMD_ADD_TOKENS", 
    "CMD_ADD_XP", 
    "CMD_APPLY_ADDITIONAL_XP", 
    "CMD_APPLY_QUEST_DELAYED_REWARD", 
    "CMD_BAN_UNBAN_USER", 
    "CMD_BATTLE_RESULTS_RECEIVED", 
    "CMD_BLUEPRINTS_CONVERT_SALE", 
    "CMD_BPF_ADD_FRAGMENTS_DEV", 
    "CMD_BPF_CONVERT_FRAGMENTS", 
    "CMD_BPF_MARK_FRAGMENTS_SEEN", 
    "CMD_BPF_STAMP", 
    "CMD_BUY_AND_EQUIP_ITEM", 
    "CMD_BUY_AND_EQUIP_TMAN", 
    "CMD_BUY_BATTLE_PASS", 
    "CMD_BUY_BATTLE_PASS_LEVELS", 
    "CMD_BUY_BATTLE_PASS_WITH_LEVELS", 
    "CMD_BUY_BERTHS", 
    "CMD_BUY_C11N_ITEMS", 
    "CMD_BUY_GOODIE", 
    "CMD_BUY_ITEM", 
    "CMD_BUY_POTAPOV_QUEST_SLOT", 
    "CMD_BUY_POTAPOV_QUEST_TILE", 
    "CMD_BUY_PROGRESS_LVL_C11N_ITEMS", 
    "CMD_BUY_SLOT", 
    "CMD_BUY_TMAN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_CHANGE_EVENT_ENQUEUE_DATA", 
    "CMD_CLEAR_COMMENDATIONS_MESSAGE_STATE", 
    "CMD_COMPLETE_ACTIVE_CHALLENGE", 
    "CMD_COMPLETE_ACTIVE_CHALLENGE_QUEST", 
    "CMD_COMPLETE_DAILY_QUEST", 
    "CMD_COMPLETE_PERSONAL_MISSION", 
    "CMD_COMPLETE_QUESTS_DEV", 
    "CMD_COMPLETE_WEEKLY_QUEST_DEV", 
    "CMD_CONVERT_JUNK_TANKMEN", 
    "CMD_CONVERT_OBSOLETE_SKILLS", 
    "CMD_DEACTIVATE_CLAN_BOOSTERS", 
    "CMD_DEL_INT_USER_SETTINGS", 
    "CMD_DEQUEUE_FROM_BATTLE_QUEUE", 
    "CMD_DISMISS_TMAN", 
    "CMD_DISMOUNT_ENHANCEMENT", 
    "CMD_DRAW_FREE_AWARD_LISTS", 
    "CMD_DRAW_TOKENS", 
    "CMD_DSTR_MODERNIZED_OPTDEV", 
    "CMD_EARN_ALL_SKILLS", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EMPTY_BARRACKS", 
    "CMD_ENQUEUE_IN_BATTLE_QUEUE", 
    "CMD_EQUIP", 
    "CMD_EQUIP_ENHANCEMENT", 
    "CMD_EQUIP_EQS", 
    "CMD_EQUIP_OPTDEV", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_SHELLS", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FAIL_ACTIVE_CHALLENGE_QUEST", 
    "CMD_FILL_ALL_TMEN_SKILLS", 
    "CMD_FLUSH_ARENA_RELATIONS", 
    "CMD_FORCE_QUEUE", 
    "CMD_FREE_XP_CONV", 
    "CMD_GENERATE_SSR_JWT_TOKEN", 
    "CMD_GET_AVATAR_SYNC", 
    "CMD_GET_POTAPOV_QUEST_REWARD", 
    "CMD_GET_SINGLE_TOKEN", 
    "CMD_GET_TANKMAN_GIFT", 
    "CMD_GIVE_ALL_TMEN_MAX_XP", 
    "CMD_GIVE_ATTENDANCE_REWARD_DEV", 
    "CMD_GRANT_ENTITLEMENT", 
    "CMD_IDLE_CREW_XP_SELECT_VEHICLE", 
    "CMD_INVITATION_ACCEPT", 
    "CMD_INVITATION_DECLINE", 
    "CMD_INVITATION_SEND", 
    "CMD_LEARN_CREW_BOOK", 
    "CMD_LOCK_DOG_TAG_COMPONENTS_DEV", 
    "CMD_LOG_CLIENT_UX_EVENTS", 
    "CMD_LOG_CLIENT_XMPP_EVENTS", 
    "CMD_LOOTBOX_ACCEPT_REWARD", 
    "CMD_LOOTBOX_GETINFO", 
    "CMD_LOOTBOX_OPEN", 
    "CMD_LOOTBOX_REROLL", 
    "CMD_LOOTBOX_RESET_STATS", 
    "CMD_MAKE_DENUNCIATION", 
    "CMD_NOTIFICATION_REPLY", 
    "CMD_OBTAIN_ALL", 
    "CMD_OBTAIN_VEHICLE", 
    "CMD_PAUSE_POTAPOV_QUESTS", 
    "CMD_PAWN_FREE_AWARD_LIST", 
    "CMD_PET_ACTIVATE_EVENT_DEV", 
    "CMD_PET_SYSTEM_ADD_PET_DEV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_ADD_SYNERGY_DEV", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_PRB_ACCEPT_INVITE", 
    "CMD_PRB_ASSIGN", 
    "CMD_PRB_CH_ARENA", 
    "CMD_PRB_CH_ARENAVOIP", 
    "CMD_PRB_CH_COMMENT", 
    "CMD_PRB_CH_GAMEPLAYSMASK", 
    "CMD_PRB_CH_ROUND", 
    "CMD_PRB_DECLINE_INVITE", 
    "CMD_PRB_JOIN", 
    "CMD_PRB_KICK", 
    "CMD_PRB_LEAVE", 
    "CMD_PRB_NOT_READY", 
    "CMD_PRB_OPEN", 
    "CMD_PRB_READY", 
    "CMD_PRB_SWAP_GROUPS_WITHIN_TEAM", 
    "CMD_PRB_SWAP_TEAM", 
    "CMD_PRB_SWAP_TEAMS_WITHIN_GROUP", 
    "CMD_PRB_TEAM_NOT_READY", 
    "CMD_PRB_TEAM_READY", 
    "CMD_PREMIUM", 
    "CMD_PROCESS_RECEIPT_LIST", 
    "CMD_QUERY_BALANCE_INFO", 
    "CMD_RANK_UPDATED", 
    "CMD_RECEIVE_OFFER_GIFT", 
    "CMD_RECEIVE_OFFER_GIFT_MULTIPLE", 
    "CMD_RECOMPUTE_PRESTIGE_POINTS", 
    "CMD_REGISTER_BATTLES_WITH_PLAYER_SATISFACTION_MGR", 
    "CMD_REMOVE_FORCE_ONBOARDING", 
    "CMD_REMOVE_GOODIES_DEV", 
    "CMD_REPAIR", 
    "CMD_REQ_ACCOUNT_DOSSIER", 
    "CMD_REQ_BATTLE_RESULTS", 
    "CMD_REQ_MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "CMD_REQ_PLAYERS_GLOBAL_RATING", 
    "CMD_REQ_PLAYER_CLAN_INFO", 
    "CMD_REQ_PLAYER_GLOBAL_RATING", 
    "CMD_REQ_PLAYER_INFO", 
    "CMD_REQ_PREBATTLES", 
    "CMD_REQ_PREBATTLES_BY_CREATOR", 
    "CMD_REQ_PREBATTLE_ROSTER", 
    "CMD_REQ_QUEUE_INFO", 
    "CMD_REQ_SERVER_STATS", 
    "CMD_REQ_VEHICLE_DOSSIER", 
    "CMD_REROLL_DAILY_QUEST", 
    "CMD_REROLL_DAILY_QUEST_DEV", 
    "CMD_REROLL_WEEKLY_QUEST", 
    "CMD_REROLL_WEEKLY_QUEST_DEV", 
    "CMD_RESERVED", 
    "CMD_RESET_ALL_TMEN_SKILLS", 
    "CMD_RESET_BONUS_QUEST", 
    "CMD_RESET_C11N_ITEMS_NOVELTY", 
    "CMD_RESET_CHALLENGE_PROGRESS", 
    "CMD_RESET_INVENTORY_LOCKS", 
    "CMD_RESET_PERK_FOR_BATTLE", 
    "CMD_RESET_POTAPOV_QUESTS", 
    "CMD_RESET_REROLL_TIMEOUT", 
    "CMD_RESET_SESSION_STAT", 
    "CMD_RESET_WEEKLY_REROLL_TIMEOUT", 
    "CMD_RETURN_CREW", 
    "CMD_RUN_QUEST", 
    "CMD_SELECT_BADGES", 
    "CMD_SELECT_POTAPOV_QUESTS", 
    "CMD_SELL_C11N_ITEMS", 
    "CMD_SELL_ITEM", 
    "CMD_SELL_MULTIPLE_ITEMS", 
    "CMD_SELL_VEHICLE", 
    "CMD_SET_ACCOUNT_WTR", 
    "CMD_SET_ACHIEVEMENTS20_LAYOUT", 
    "CMD_SET_ACTIVE_CHALLENGE_ATTEMPTS", 
    "CMD_SET_ACTIVE_VEH_SEASON", 
    "CMD_SET_AND_FILL_LAYOUTS", 
    "CMD_SET_ANONYMIZER_STATE", 
    "CMD_SET_BATTLE_NAMES", 
    "CMD_SET_BATTLE_PASS_CHAPTER", 
    "CMD_SET_CHALLENGE_COMPLETIONS", 
    "CMD_SET_CHALLENGE_RESTARTS_USED", 
    "CMD_SET_CUSTOM_ROLE_SLOT", 
    "CMD_SET_DOG_TAG_COMPONENT_PROGRESS_DEV", 
    "CMD_SET_DOSSIER_FIELD", 
    "CMD_SET_EPIC_REWARD_TOKENS", 
    "CMD_SET_LANGUAGE", 
    "CMD_SET_MONEY", 
    "CMD_SET_OFFER_BANNER_SEEN", 
    "CMD_SET_PREMIUM", 
    "CMD_SET_RANKED_INFO", 
    "CMD_SET_RESERVES_PIGGY_BANK_DEV", 
    "CMD_SMASH_PIGGY_BANK_DEV", 
    "CMD_SUBMIT_PLAYER_SATISFACTION_RATING", 
    "CMD_SWITCH_LAYOUT", 
    "CMD_SYNC_DATA", 
    "CMD_SYNC_DOSSIERS", 
    "CMD_SYNC_GIFTS", 
    "CMD_SYNC_SHOP", 
    "CMD_TELECOM_RENTALS_RENT_TANK", 
    "CMD_TELECOM_RENTALS_TOGGLE_ACTIVE", 
    "CMD_TELECOM_RENTALS_VEHICLE_RENT_AMOUNT", 
    "CMD_TMAN_ADD_CREW_SKIN", 
    "CMD_TMAN_ADD_MULTIPLE_SKILLS", 
    "CMD_TMAN_ADD_SKILL", 
    "CMD_TMAN_CHANGE_ROLE", 
    "CMD_TMAN_DROP_SKILLS", 
    "CMD_TMAN_EQUIP_CREW_SKIN", 
    "CMD_TMAN_PASSPORT", 
    "CMD_TMAN_RECRUIT", 
    "CMD_TMAN_RESPEC", 
    "CMD_TMAN_RESTORE", 
    "CMD_TMAN_UNEQUIP_CREW_SKIN", 
    "CMD_TOGGLE_RENEWABLE_SUB_DEV", 
    "CMD_TOGGLE_SWITCH_LAYOUT", 
    "CMD_TRADE_IN_ADD_TOKEN", 
    "CMD_TRADE_IN_REMOVE_TOKEN", 
    "CMD_TRAINING_TMAN", 
    "CMD_TRANSFER_TMAN_XP", 
    "CMD_TURNOFF_WINBACK_BATTLES", 
    "CMD_UNLOCK", 
    "CMD_UNLOCK_ALL", 
    "CMD_UNLOCK_ALL_DOG_TAG_COMPONENTS_DEV", 
    "CMD_UNLOCK_DOG_TAG_COMPONENTS_DEV", 
    "CMD_UPDATE_ENTITLEMENT_IN_TEMPORARY_CACHE", 
    "CMD_UPDATE_MAPS_BLACK_LIST", 
    "CMD_UPDATE_PLAYER_DOG_TAG", 
    "CMD_UPDATE_SETTING", 
    "CMD_UPDATE_USER_RELATIONS", 
    "CMD_UPGRADE_OPTDEV", 
    "CMD_VEHICLE_CHANGE_NATION", 
    "CMD_VEHICLE_TRADE_IN", 
    "CMD_VEH_APPLY_OUTFIT", 
    "CMD_VEH_SETTINGS", 
    "CMD_VERIFY_FIN_PSWD", 
    "CMD_VPP_DISCARD_PAIRS", 
    "CMD_VPP_SELECT_PAIR", 
    "CMD_VPP_UNLOCK_ITEMS", 
    "CMD_VP

### AccountCommands.BUY_VEHICLE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW", 
    "NONE", 
    "SHELLS"
  ], 
  "bases": []
}

### AccountCommands.CLAIM_REWARD_FOR_POST_PROGRESSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ACTIVATE_CLAN_BOOSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ACTIVATE_GOODIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ACTIVATE_POTAPOV_BRANCHES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ACTIVATE_RENEWABLE_SUB_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_ALL_UNIQUE_TMEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_BATTLE_PASS_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_CREW_BOOK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_CUSTOMIZATION_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_EXPIRING_GOODIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_FREE_AWARD_LISTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_GOODIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_INT_USER_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_MENTORING_LICENSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_PERK_TO_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_TMAN_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ADD_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_APPLY_ADDITIONAL_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_APPLY_QUEST_DELAYED_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BAN_UNBAN_USER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BATTLE_RESULTS_RECEIVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BLUEPRINTS_CONVERT_SALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BPF_ADD_FRAGMENTS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BPF_CONVERT_FRAGMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BPF_MARK_FRAGMENTS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BPF_STAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_AND_EQUIP_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_AND_EQUIP_TMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_BATTLE_PASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_BATTLE_PASS_LEVELS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_BATTLE_PASS_WITH_LEVELS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_BERTHS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_C11N_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_GOODIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_POTAPOV_QUEST_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_POTAPOV_QUEST_TILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_PROGRESS_LVL_C11N_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_TMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_BUY_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CHALLENGE_ACTIVATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CHALLENGE_RESTART

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CHALLENGE_SURRENDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CHANGE_EVENT_ENQUEUE_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CLEAR_COMMENDATIONS_MESSAGE_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_ACTIVE_CHALLENGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_ACTIVE_CHALLENGE_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_DAILY_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_PERSONAL_MISSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_QUESTS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_COMPLETE_WEEKLY_QUEST_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CONVERT_JUNK_TANKMEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_CONVERT_OBSOLETE_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DEACTIVATE_CLAN_BOOSTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DEL_INT_USER_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DEQUEUE_FROM_BATTLE_QUEUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DISMISS_TMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DISMOUNT_ENHANCEMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DRAW_FREE_AWARD_LISTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DRAW_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_DSTR_MODERNIZED_OPTDEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EARN_ALL_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EASY_TANK_EQUIP_APPLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EMPTY_BARRACKS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_ENQUEUE_IN_BATTLE_QUEUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_ENHANCEMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_EQS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_OPTDEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_OPT_DEVS_SEQUENCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_SHELLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EQUIP_TMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_EXCHANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_FAIL_ACTIVE_CHALLENGE_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_FILL_ALL_TMEN_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_FLUSH_ARENA_RELATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_FORCE_QUEUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_FREE_XP_CONV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GENERATE_SSR_JWT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GET_AVATAR_SYNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GET_POTAPOV_QUEST_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GET_SINGLE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GET_TANKMAN_GIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GIVE_ALL_TMEN_MAX_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GIVE_ATTENDANCE_REWARD_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_GRANT_ENTITLEMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_IDLE_CREW_XP_SELECT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_INVITATION_ACCEPT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_INVITATION_DECLINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_INVITATION_SEND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LEARN_CREW_BOOK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOCK_DOG_TAG_COMPONENTS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOG_CLIENT_UX_EVENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOG_CLIENT_XMPP_EVENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOOTBOX_ACCEPT_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOOTBOX_GETINFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOOTBOX_OPEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOOTBOX_REROLL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_LOOTBOX_RESET_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_MAKE_DENUNCIATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_NOTIFICATION_REPLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_OBTAIN_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_OBTAIN_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PAUSE_POTAPOV_QUESTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PAWN_FREE_AWARD_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_ACTIVATE_EVENT_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_ADD_PET_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_ADD_SYNERGY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_ADD_SYNERGY_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_BUY_PET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_INTERACT_WITH_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_SELECT_ACTIVE_PET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_SELECT_PET_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_ACCEPT_INVITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_ASSIGN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_CH_ARENA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_CH_ARENAVOIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_CH_COMMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_CH_GAMEPLAYSMASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_CH_ROUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_DECLINE_INVITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_JOIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_KICK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_LEAVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_NOT_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_OPEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_SWAP_GROUPS_WITHIN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_SWAP_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_SWAP_TEAMS_WITHIN_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_TEAM_NOT_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PRB_TEAM_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_PROCESS_RECEIPT_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_QUERY_BALANCE_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RANK_UPDATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RECEIVE_OFFER_GIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RECEIVE_OFFER_GIFT_MULTIPLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RECOMPUTE_PRESTIGE_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REGISTER_BATTLES_WITH_PLAYER_SATISFACTION_MGR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REMOVE_FORCE_ONBOARDING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REMOVE_GOODIES_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REPAIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_ACCOUNT_DOSSIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_BATTLE_RESULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_MAPS_TRAINING_INITIAL_CONFIGURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PLAYERS_GLOBAL_RATING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PLAYER_CLAN_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PLAYER_GLOBAL_RATING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PLAYER_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PREBATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PREBATTLES_BY_CREATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_PREBATTLE_ROSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_QUEUE_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_SERVER_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REQ_VEHICLE_DOSSIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REROLL_DAILY_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REROLL_DAILY_QUEST_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REROLL_WEEKLY_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_REROLL_WEEKLY_QUEST_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESERVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_ALL_TMEN_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_BONUS_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_C11N_ITEMS_NOVELTY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_CHALLENGE_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_INVENTORY_LOCKS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_PERK_FOR_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_POTAPOV_QUESTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_REROLL_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_SESSION_STAT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RESET_WEEKLY_REROLL_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RETURN_CREW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_RUN_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELECT_BADGES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELECT_POTAPOV_QUESTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELL_C11N_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELL_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELL_MULTIPLE_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SELL_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_ACCOUNT_WTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_ACHIEVEMENTS20_LAYOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_ACTIVE_CHALLENGE_ATTEMPTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_ACTIVE_VEH_SEASON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_AND_FILL_LAYOUTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_ANONYMIZER_STATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_BATTLE_NAMES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_BATTLE_PASS_CHAPTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_CHALLENGE_COMPLETIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_CHALLENGE_RESTARTS_USED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_CUSTOM_ROLE_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_DOG_TAG_COMPONENT_PROGRESS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_DOSSIER_FIELD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_EPIC_REWARD_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_LANGUAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_MONEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_OFFER_BANNER_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_RANKED_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SET_RESERVES_PIGGY_BANK_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SMASH_PIGGY_BANK_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SUBMIT_PLAYER_SATISFACTION_RATING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SWITCH_LAYOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SYNC_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SYNC_DOSSIERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SYNC_GIFTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_SYNC_SHOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TELECOM_RENTALS_RENT_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TELECOM_RENTALS_TOGGLE_ACTIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TELECOM_RENTALS_VEHICLE_RENT_AMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_ADD_CREW_SKIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_ADD_MULTIPLE_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_ADD_SKILL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_CHANGE_ROLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_DROP_SKILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_EQUIP_CREW_SKIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_PASSPORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_RECRUIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_RESPEC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_RESTORE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TMAN_UNEQUIP_CREW_SKIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TOGGLE_RENEWABLE_SUB_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TOGGLE_SWITCH_LAYOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TRADE_IN_ADD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TRADE_IN_REMOVE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TRAINING_TMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TRANSFER_TMAN_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_TURNOFF_WINBACK_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UNLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UNLOCK_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UNLOCK_ALL_DOG_TAG_COMPONENTS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UNLOCK_DOG_TAG_COMPONENTS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPDATE_ENTITLEMENT_IN_TEMPORARY_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPDATE_MAPS_BLACK_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPDATE_PLAYER_DOG_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPDATE_SETTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPDATE_USER_RELATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_UPGRADE_OPTDEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VEHICLE_CHANGE_NATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VEHICLE_TRADE_IN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VEH_APPLY_OUTFIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VEH_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VERIFY_FIN_PSWD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VPP_DISCARD_PAIRS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VPP_SELECT_PAIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VPP_UNLOCK_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_VPP_UNLOCK_TREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WATCH_REPLAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WEEKLY_QUEST_NEW_WEEK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WEEKLY_QUEST_REROLL_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_ACTIVATE_PRO_BOOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_ACTIVATE_PRO_BOOST_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_NEW_GAME_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_REFRESH_PRO_BOOST_COOLDOWN_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_SET_SERVICE_RECORD_CUSTOMIZATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.CMD_WOT_PLUS_SIMULATE_WG_MONEY_UPDATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.KEYS_ARE_UNIQUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AccountCommands.LOCK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

### AccountCommands.REQUEST_ID_NON_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.REQUEST_ID_NO_RESPONSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.REQUEST_ID_PREBATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.REQUEST_ID_PREBATTLE_ROSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.REQUEST_ID_UNRESERVED_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.REQUEST_ID_UNRESERVED_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_CACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_CENTER_DISCONNECTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_DISABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_FAILURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_HIDDEN_DOSSIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_LOCKED_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_NON_PLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_NOT_AVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_RATE_LIMIT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_SHOP_DESYNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_STREAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_SUCCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.RES_WRONG_ARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.STREAM_ID_ACCOUNT_CMDS_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.STREAM_ID_ACCOUNT_CMDS_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AccountCommands.VEHICLE_EXTRA_SETTING_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NONE", 
    "NOT_ACTIVE_IN_NATION_GROUP", 
    "WIPE_MASK"
  ], 
  "bases": []
}

### AccountCommands.VEHICLE_SETTINGS_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AUTO_EQUIP", 
    "AUTO_EQUIP_BOOSTER", 
    "AUTO_LOAD", 
    "AUTO_RENT_CUSTOMIZATION", 
    "AUTO_REPAIR", 
    "AUTO_RETURN", 
    "GROUP_0", 
    "NONE", 
    "NO_BATTLE", 
    "ORIGINAL_CREW", 
    "XP_TO_TMAN"
  ], 
  "bases": []
}

### AccountCommands.isCodeValid

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/AccountCommands.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountCommands.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:36Z | runtime_introspection | Read-only REPL inventory: 290 symbols and 0 relationships.
