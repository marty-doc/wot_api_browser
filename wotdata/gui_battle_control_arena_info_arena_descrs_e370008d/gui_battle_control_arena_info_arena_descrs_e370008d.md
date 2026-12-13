# gui.battle_control.arena_info.arena_descrs runtime API

- Module: gui.battle_control.arena_info.arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:06Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ArenaDescriptionWithInvitation", 
    "ArenaWithBasesDescription", 
    "ArenaWithL10nDescription", 
    "ArenaWithLabelDescription", 
    "BattleReplay", 
    "BattleRoyaleDescription", 
    "DefaultArenaGuiDescription", 
    "EpicBattlesDescription", 
    "FLBattleTypeDescription", 
    "IArenaGuiDescription", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "MENU", 
    "R", 
    "WinStatus", 
    "_getDefaultTeamName", 
    "absolute_import", 
    "backport", 
    "collectArenaDescrs", 
    "createDescription", 
    "dependency", 
    "functions", 
    "getNecessaryArenaFrameName", 
    "getPrebattleFullDescription", 
    "guiType", 
    "i18n", 
    "registerArenaDescrs", 
    "settings", 
    "toUpper", 
    "weakref"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDescriptionString", 
    "getFrameLabel", 
    "getLegacyFrameLabel", 
    "isInvitationEnabled", 
    "isQuestEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isQuestEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_decorated", 
    "_l10nDescription", 
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamWinStatus

- Kind: method
- Signature: (self, team, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isBaseExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isPersonalDataSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isQuestEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.setPersonalData

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFrameLabel", 
    "getLegacyFrameLabel"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
}

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
}

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getScreenIcon", 
    "getWinString"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription"
}

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_getScreenImg", 
    "_isPersonalDataSet", 
    "_questInfo", 
    "_selectedQuestIDs", 
    "_selectedQuestInfo", 
    "_team", 
    "_visitor", 
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getRespawnIcon", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
  ]
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription._getScreenImg

- Kind: method
- Signature: (self, subdir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getRespawnIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamWinStatus

- Kind: method
- Signature: (self, team, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isBaseExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isPersonalDataSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isQuestEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.setPersonalData

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EpicBattlesDescription__lobbyContext", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getReservesModifier", 
    "getTeamName", 
    "getWinString"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
  ]
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getTeamName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Kind: method
- Signature: (descriptionType, reservesModifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getBattleTypeIconPath

- Kind: method
- Signature: (reservesModifier=, sizeFolder=c_136x136)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getDescription

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getShortDescription

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getTitle

- Kind: method
- Signature: (reservesModifier=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamWinStatus

- Kind: method
- Signature: (self, team, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isBaseExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isPersonalDataSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isQuestEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.setPersonalData

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

### gui.battle_control.arena_info.arena_descrs.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.arena_info.arena_descrs.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.battle_control.arena_info.arena_descrs.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

### gui.battle_control.arena_info.arena_descrs._getDefaultTeamName

- Kind: function
- Signature: (isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.collectArenaDescrs

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.createDescription

- Kind: function
- Signature: (arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.getNecessaryArenaFrameName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.getPrebattleFullDescription

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.guiType

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.arena_info.arena_descrs.registerArenaDescrs

- Kind: function
- Signature: (guiType, arenaDescrClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.arena_descrs.toUpper

- Kind: function
- Signature: (string)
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

- gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription._getScreenImg (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getRespawnIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_descrs.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_descrs.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.browser_customtitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.classesShort (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.contextmenu (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.datetime_months (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_full (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_short (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.denunciation (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.header_level (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.internetProviderName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.internetProviderTariff (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.levels (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.levels_roman (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.nations (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.tank_params (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.MENU.tankmen (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.empty (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.isLose (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.isValid (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — DECLARES_METHOD → gui.battle_control.arena_info.arena_descrs.WinStatus.isWin (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.shared.utils.functions (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:57Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 181 relationships.
