# Static script analysis

- Source: scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/account_settings.pyc
- Source type: loose
- Package: 
- SHA-1: 2a9c493a95f6bd0dedd061d4965a793958e8e179
- Status: **BYTECODE_DECOMPILED**
- Module: account_settings

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getLastSeenQuestData — function (line 6)
  - Arguments: questID
- getLastSeenQuestData.settings — assignment (line 7)
- setLastSeenQuestData — function (line 12)
  - Arguments: questID; questData
- setLastSeenQuestData.settings — assignment (line 13)
- setUmgProgressionPointsSeen — function (line 19)
  - Arguments: curPoints
- setUmgProgressionPointsSeen.settings — assignment (line 20)
- getPrevUmgProgressionPointsSeen — function (line 25)
- getPrevUmgProgressionPointsSeen.settings — assignment (line 26)
- markUmgEntryPointSeen — function (line 30)
- markUmgEntryPointSeen.settings — assignment (line 31)
- getUmgEntryPointSeen — function (line 36)
- getUmgEntryPointSeen.settings — assignment (line 37)

## Imports and inheritance

- account_settings -> __future__ (IMPORTS, line 2)
- account_settings -> account_helpers (IMPORTS, line 3)
- account_settings -> account_helpers.AccountSettings (IMPORTS, line 4)

## Function and method calls

- getLastSeenQuestData -> AccountSettings.getUIFlag (line 7)
- getLastSeenQuestData -> settings.setdefault().setdefault (line 8)
- getLastSeenQuestData -> settings.setdefault (line 8)
- setLastSeenQuestData -> AccountSettings.getUIFlag (line 13)
- setLastSeenQuestData -> settings.setdefault (line 14)
- setLastSeenQuestData -> AccountSettings.setUIFlag (line 16)
- setUmgProgressionPointsSeen -> AccountSettings.getUIFlag (line 20)
- setUmgProgressionPointsSeen -> AccountSettings.setUIFlag (line 22)
- getPrevUmgProgressionPointsSeen -> AccountSettings.getUIFlag (line 26)
- getPrevUmgProgressionPointsSeen -> settings.get (line 27)
- markUmgEntryPointSeen -> AccountSettings.getUIFlag (line 31)
- markUmgEntryPointSeen -> AccountSettings.setUIFlag (line 33)
- getUmgEntryPointSeen -> AccountSettings.getUIFlag (line 37)
- getUmgEntryPointSeen -> settings.get (line 38)

## Attribute access

- AccountSettings.getUIFlag [LOAD] (line 7)
- settings.setdefault().setdefault [LOAD] (line 8)
- settings.setdefault [LOAD] (line 8)
- AccountSettings.getUIFlag [LOAD] (line 13)
- settings.setdefault [LOAD] (line 14)
- AccountSettings.setUIFlag [LOAD] (line 16)
- AccountSettings.getUIFlag [LOAD] (line 20)
- AccountSettings.setUIFlag [LOAD] (line 22)
- AccountSettings.getUIFlag [LOAD] (line 26)
- settings.get [LOAD] (line 27)
- AccountSettings.getUIFlag [LOAD] (line 31)
- AccountSettings.setUIFlag [LOAD] (line 33)
- AccountSettings.getUIFlag [LOAD] (line 37)
- settings.get [LOAD] (line 38)

## Control flow and exception handling

- RETURN in getLastSeenQuestData (line 9)
- RETURN in getPrevUmgProgressionPointsSeen (line 27)
- RETURN in getUmgEntryPointSeen (line 38)

## Name references

- AccountSettings in getLastSeenQuestData (line 7)
- COMP7_LIGHT_UI_SECTION in getLastSeenQuestData (line 7)
- settings in getLastSeenQuestData (line 8)
- COMP7_LIGHT_UMG_SEEN_QUESTS in getLastSeenQuestData (line 8)
- questID in getLastSeenQuestData (line 8)
- True in getLastSeenQuestData (line 8)
- settings in getLastSeenQuestData (line 9)
- COMP7_LIGHT_UMG_SEEN_QUESTS in getLastSeenQuestData (line 9)
- questID in getLastSeenQuestData (line 9)
- AccountSettings in setLastSeenQuestData (line 13)
- COMP7_LIGHT_UI_SECTION in setLastSeenQuestData (line 13)
- settings in setLastSeenQuestData (line 14)
- COMP7_LIGHT_UMG_SEEN_QUESTS in setLastSeenQuestData (line 14)
- settings in setLastSeenQuestData (line 15)
- COMP7_LIGHT_UMG_SEEN_QUESTS in setLastSeenQuestData (line 15)
- questID in setLastSeenQuestData (line 15)
- questData in setLastSeenQuestData (line 15)
- AccountSettings in setLastSeenQuestData (line 16)
- COMP7_LIGHT_UI_SECTION in setLastSeenQuestData (line 16)
- settings in setLastSeenQuestData (line 16)
- AccountSettings in setUmgProgressionPointsSeen (line 20)
- COMP7_LIGHT_UI_SECTION in setUmgProgressionPointsSeen (line 20)
- settings in setUmgProgressionPointsSeen (line 21)
- COMP7_LIGHT_UMG_PROGRESSION_POINTS_SEEN in setUmgProgressionPointsSeen (line 21)
- curPoints in setUmgProgressionPointsSeen (line 21)
- AccountSettings in setUmgProgressionPointsSeen (line 22)
- COMP7_LIGHT_UI_SECTION in setUmgProgressionPointsSeen (line 22)
- settings in setUmgProgressionPointsSeen (line 22)
- AccountSettings in getPrevUmgProgressionPointsSeen (line 26)
- COMP7_LIGHT_UI_SECTION in getPrevUmgProgressionPointsSeen (line 26)
- settings in getPrevUmgProgressionPointsSeen (line 27)
- COMP7_LIGHT_UMG_PROGRESSION_POINTS_SEEN in getPrevUmgProgressionPointsSeen (line 27)
- AccountSettings in markUmgEntryPointSeen (line 31)
- COMP7_LIGHT_UI_SECTION in markUmgEntryPointSeen (line 31)
- settings in markUmgEntryPointSeen (line 32)
- COMP7_LIGHT_UMG_ENTRY_POINT_SEEN in markUmgEntryPointSeen (line 32)
- True in markUmgEntryPointSeen (line 32)
- AccountSettings in markUmgEntryPointSeen (line 33)
- COMP7_LIGHT_UI_SECTION in markUmgEntryPointSeen (line 33)
- settings in markUmgEntryPointSeen (line 33)
- AccountSettings in getUmgEntryPointSeen (line 37)
- COMP7_LIGHT_UI_SECTION in getUmgEntryPointSeen (line 37)
- settings in getUmgEntryPointSeen (line 38)
- COMP7_LIGHT_UMG_ENTRY_POINT_SEEN in getUmgEntryPointSeen (line 38)
- False in getUmgEntryPointSeen (line 38)
