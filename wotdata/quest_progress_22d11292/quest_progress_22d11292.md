# quest_progress runtime API

- Module: quest_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:31Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### quest_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AllProgressCollector", 
    "BaseQuestProgress", 
    "BattlesSeries", 
    "BattlesSeriesProgressBuilder", 
    "BinaryProgress", 
    "BinaryProgressBuilder", 
    "CONFIG_KEYS", 
    "ChangedProgressCollector", 
    "Counter", 
    "CounterProgress", 
    "CounterProgressBuilder", 
    "CumulativeOnlyProgressCollector", 
    "IDataCollector", 
    "IProgress", 
    "IProgressBuilder", 
    "PROGRESS_TEMPLATE", 
    "Progress", 
    "ProgressStorage", 
    "QUEST_PROGRESS_STATE", 
    "ValueProgress", 
    "ValueProgressBuilder", 
    "absolute_import", 
    "hasCorrespondedCamouflage", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "zip"
  ]
}

### quest_progress.AllProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "quest_progress.IDataCollector"
  ]
}

### quest_progress.AllProgressCollector.collect

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.AllProgressCollector"
}

### quest_progress.AllProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.AllProgressCollector"
}

### quest_progress.BaseQuestProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "checkProgressForCountdown", 
    "getAdditionalProgressIDs", 
    "getInitialValueForUpdate", 
    "getMainProgress", 
    "getProgress", 
    "getProgressBeforeFailed", 
    "getProgresses", 
    "increaseBattleSeriesUntilCompleteOrFail", 
    "increaseCounterSeriesUntilComplete", 
    "increaseCounterUntilComplete", 
    "increaseEveryProgress", 
    "increaseSeriesUntilComplete", 
    "increaseSumProgress", 
    "increaseUntilComplete", 
    "isAward", 
    "isCompleted", 
    "isFailed", 
    "isFinished", 
    "isMultiplied", 
    "isPreliminaryCompleted", 
    "isZero", 
    "save", 
    "setCompleted", 
    "setFailed", 
    "setFailedIfNotCompleted", 
    "setWasCompleted", 
    "setWasFailed", 
    "setZero", 
    "updateIfConditionsAreAlreadySolved", 
    "updateUntilComplete", 
    "wasCompleted", 
    "wasFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_progress.BaseQuestProgress.checkProgressForCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getAdditionalProgressIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getInitialValueForUpdate

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getMainProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getProgress

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getProgressBeforeFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.getProgresses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseBattleSeriesUntilCompleteOrFail

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseCounterSeriesUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseCounterUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseEveryProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseSeriesUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseSumProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.increaseUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isAward

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isFinished

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isMultiplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isPreliminaryCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.isZero

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setFailedIfNotCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setWasCompleted

- Kind: method
- Signature: (self, progressID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setWasFailed

- Kind: method
- Signature: (self, progressID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.setZero

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.updateIfConditionsAreAlreadySolved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.updateUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.wasCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BaseQuestProgress.wasFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress"
}

### quest_progress.BattlesSeries

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_setCfg", 
    "addBattle", 
    "checkIsCompleted", 
    "getBattles", 
    "getBattlesLimit", 
    "getFailedBattles", 
    "getGoal", 
    "getProgress", 
    "getSuccessfullBattles", 
    "isZero", 
    "setBattles", 
    "setGoal", 
    "setZero", 
    "updateProgress"
  ], 
  "bases": [
    "quest_progress.Progress"
  ]
}

### quest_progress.BattlesSeries._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.addBattle

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getBattlesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getFailedBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.getSuccessfullBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.isZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.setBattles

- Kind: method
- Signature: (self, battles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.setGoal

- Kind: method
- Signature: (self, goal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.setZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeries.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries"
}

### quest_progress.BattlesSeriesProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build", 
    "getTemplateID"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

### quest_progress.BattlesSeriesProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeriesProgressBuilder"
}

### quest_progress.BattlesSeriesProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeriesProgressBuilder"
}

### quest_progress.BinaryProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_setCfg", 
    "checkIsCompleted", 
    "isDelay"
  ], 
  "bases": [
    "quest_progress.Progress"
  ]
}

### quest_progress.BinaryProgress._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgress"
}

### quest_progress.BinaryProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgress"
}

### quest_progress.BinaryProgress.isDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgress"
}

### quest_progress.BinaryProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build", 
    "getTemplateID"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

### quest_progress.BinaryProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgressBuilder"
}

### quest_progress.BinaryProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgressBuilder"
}

### quest_progress.CONFIG_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLES_UNIQUE_VEHICLES", 
    "GOAL", 
    "IS_AWARD", 
    "IS_MAIN", 
    "PARAMS", 
    "UNIQUE_BATTLES_COUNT", 
    "UNIQUE_VEHICLE", 
    "VISIBLE_SCOPE"
  ], 
  "bases": []
}

### quest_progress.ChangedProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "quest_progress.IDataCollector"
  ]
}

### quest_progress.ChangedProgressCollector.collect

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ChangedProgressCollector"
}

### quest_progress.ChangedProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ChangedProgressCollector"
}

### quest_progress.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### quest_progress.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter"
}

### quest_progress.CounterProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_setCfg", 
    "addValue", 
    "checkIsCompleted", 
    "getCounter", 
    "getProgress", 
    "getTotalCount", 
    "getTotalGoal", 
    "getUniqueCount", 
    "getUniqueGoal", 
    "getUniqueKeys", 
    "setCounter", 
    "updateProgress"
  ], 
  "bases": [
    "quest_progress.Progress"
  ]
}

### quest_progress.CounterProgress._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.addValue

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getTotalGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getUniqueCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getUniqueGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.getUniqueKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.setCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress"
}

### quest_progress.CounterProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build", 
    "getTemplateID"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

### quest_progress.CounterProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgressBuilder"
}

### quest_progress.CounterProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgressBuilder"
}

### quest_progress.CumulativeOnlyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "quest_progress.IDataCollector"
  ]
}

### quest_progress.CumulativeOnlyProgressCollector.collect

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CumulativeOnlyProgressCollector"
}

### quest_progress.CumulativeOnlyProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CumulativeOnlyProgressCollector"
}

### quest_progress.IDataCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_progress.IDataCollector.collect

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IDataCollector"
}

### quest_progress.IDataCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IDataCollector"
}

### quest_progress.IProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "checkIsCompleted", 
    "getProgress", 
    "getProgressID", 
    "isChanged", 
    "markAsVisited", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_progress.IProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgress.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress"
}

### quest_progress.IProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "build", 
    "getTemplateID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_progress.IProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgressBuilder"
}

### quest_progress.IProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgressBuilder"
}

### quest_progress.PROGRESS_TEMPLATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

### quest_progress.Progress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_markAsChanged", 
    "_setCfg", 
    "checkIsCompleted", 
    "getCountDown", 
    "getDependsOnProgressID", 
    "getParam", 
    "getProgress", 
    "getProgressID", 
    "getState", 
    "getUniqueBattlesCount", 
    "getUniqueVehicles", 
    "getVisibleScope", 
    "isAward", 
    "isChanged", 
    "isCumulative", 
    "isMain", 
    "markAsVisited", 
    "setState", 
    "updateProgress"
  ], 
  "bases": [
    "quest_progress.IProgress"
  ]
}

### quest_progress.Progress._markAsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getCountDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getDependsOnProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getParam

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getUniqueBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getUniqueVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.getVisibleScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.isAward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.isCumulative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.isMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.Progress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress"
}

### quest_progress.ProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ProgressStorage__addBuilder", 
    "_ProgressStorage__escapeFailedStateForOrGroup", 
    "_ProgressStorage__progresses", 
    "_ProgressStorage__tryToGetBattlesUniqueVehiclesFromProgresses", 
    "_buildrers", 
    "_collectProgressInfo", 
    "_createProgress", 
    "_getBuilders", 
    "_orProgresses", 
    "_wasMultiplied", 
    "getAdditionalProgressIDs", 
    "getMainProgress", 
    "getProgress", 
    "getProgresses", 
    "save", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_progress.ProgressStorage._ProgressStorage__addBuilder

- Kind: method
- Signature: (self, builder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage._ProgressStorage__escapeFailedStateForOrGroup

- Kind: method
- Signature: (self, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage._ProgressStorage__tryToGetBattlesUniqueVehiclesFromProgresses

- Kind: method
- Signature: (self, savedProgresses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage._collectProgressInfo

- Kind: method
- Signature: (self, dataCollector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage._createProgress

- Kind: method
- Signature: (self, progressID, configData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage._getBuilders

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.getAdditionalProgressIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.getMainProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.getProgress

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.getProgresses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.ProgressStorage.update

- Kind: method
- Signature: (self, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage"
}

### quest_progress.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### quest_progress.ValueProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_setCfg", 
    "checkIsCompleted", 
    "getGoal", 
    "getProgress", 
    "getValue", 
    "isDynamicGoal", 
    "setGoal", 
    "setValue", 
    "updateProgress"
  ], 
  "bases": [
    "quest_progress.Progress"
  ]
}

### quest_progress.ValueProgress._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.isDynamicGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.setGoal

- Kind: method
- Signature: (self, goal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress"
}

### quest_progress.ValueProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build", 
    "getTemplateID"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

### quest_progress.ValueProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgressBuilder"
}

### quest_progress.ValueProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgressBuilder"
}

### quest_progress.hasCorrespondedCamouflage

- Kind: function
- Signature: (vehDescr, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_progress.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_progress.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_progress.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- quest_progress.AllProgressCollector — DECLARES_METHOD → quest_progress.AllProgressCollector.collect (Runtime class dictionary)
- quest_progress.AllProgressCollector — DECLARES_METHOD → quest_progress.AllProgressCollector.validate (Runtime class dictionary)
- quest_progress.AllProgressCollector — INHERITS → quest_progress.IDataCollector (Runtime class __bases__)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.checkProgressForCountdown (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getAdditionalProgressIDs (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getInitialValueForUpdate (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getMainProgress (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getProgress (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getProgressBeforeFailed (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.getProgresses (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseBattleSeriesUntilCompleteOrFail (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseCounterSeriesUntilComplete (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseCounterUntilComplete (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseEveryProgress (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseSeriesUntilComplete (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseSumProgress (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.increaseUntilComplete (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isAward (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isFailed (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isFinished (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isMultiplied (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isPreliminaryCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.isZero (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.save (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setFailed (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setFailedIfNotCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setWasCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setWasFailed (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.setZero (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.updateIfConditionsAreAlreadySolved (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.updateUntilComplete (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.wasCompleted (Runtime class dictionary)
- quest_progress.BaseQuestProgress — DECLARES_METHOD → quest_progress.BaseQuestProgress.wasFailed (Runtime class dictionary)
- quest_progress.BaseQuestProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress.BattlesSeriesProgressBuilder — DECLARES_METHOD → quest_progress.BattlesSeriesProgressBuilder.build (Runtime class dictionary)
- quest_progress.BattlesSeriesProgressBuilder — DECLARES_METHOD → quest_progress.BattlesSeriesProgressBuilder.getTemplateID (Runtime class dictionary)
- quest_progress.BattlesSeriesProgressBuilder — INHERITS → quest_progress.IProgressBuilder (Runtime class __bases__)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries._setCfg (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.addBattle (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.checkIsCompleted (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getBattles (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getBattlesLimit (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getFailedBattles (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getGoal (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getProgress (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.getSuccessfullBattles (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.isZero (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.setBattles (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.setGoal (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.setZero (Runtime class dictionary)
- quest_progress.BattlesSeries — DECLARES_METHOD → quest_progress.BattlesSeries.updateProgress (Runtime class dictionary)
- quest_progress.BattlesSeries — INHERITS → quest_progress.Progress (Runtime class __bases__)
- quest_progress.BinaryProgressBuilder — DECLARES_METHOD → quest_progress.BinaryProgressBuilder.build (Runtime class dictionary)
- quest_progress.BinaryProgressBuilder — DECLARES_METHOD → quest_progress.BinaryProgressBuilder.getTemplateID (Runtime class dictionary)
- quest_progress.BinaryProgressBuilder — INHERITS → quest_progress.IProgressBuilder (Runtime class __bases__)
- quest_progress.BinaryProgress — DECLARES_METHOD → quest_progress.BinaryProgress._setCfg (Runtime class dictionary)
- quest_progress.BinaryProgress — DECLARES_METHOD → quest_progress.BinaryProgress.checkIsCompleted (Runtime class dictionary)
- quest_progress.BinaryProgress — DECLARES_METHOD → quest_progress.BinaryProgress.isDelay (Runtime class dictionary)
- quest_progress.BinaryProgress — INHERITS → quest_progress.Progress (Runtime class __bases__)
- quest_progress.ChangedProgressCollector — DECLARES_METHOD → quest_progress.ChangedProgressCollector.collect (Runtime class dictionary)
- quest_progress.ChangedProgressCollector — DECLARES_METHOD → quest_progress.ChangedProgressCollector.validate (Runtime class dictionary)
- quest_progress.ChangedProgressCollector — INHERITS → quest_progress.IDataCollector (Runtime class __bases__)
- quest_progress.CounterProgressBuilder — DECLARES_METHOD → quest_progress.CounterProgressBuilder.build (Runtime class dictionary)
- quest_progress.CounterProgressBuilder — DECLARES_METHOD → quest_progress.CounterProgressBuilder.getTemplateID (Runtime class dictionary)
- quest_progress.CounterProgressBuilder — INHERITS → quest_progress.IProgressBuilder (Runtime class __bases__)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress._setCfg (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.addValue (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.checkIsCompleted (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getCounter (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getProgress (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getTotalCount (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getTotalGoal (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getUniqueCount (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getUniqueGoal (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.getUniqueKeys (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.setCounter (Runtime class dictionary)
- quest_progress.CounterProgress — DECLARES_METHOD → quest_progress.CounterProgress.updateProgress (Runtime class dictionary)
- quest_progress.CounterProgress — INHERITS → quest_progress.Progress (Runtime class __bases__)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.copy (Runtime class dictionary)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.elements (Runtime class dictionary)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.fromkeys (Runtime class dictionary)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.most_common (Runtime class dictionary)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.subtract (Runtime class dictionary)
- quest_progress.Counter — DECLARES_METHOD → quest_progress.Counter.update (Runtime class dictionary)
- quest_progress.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- quest_progress.CumulativeOnlyProgressCollector — DECLARES_METHOD → quest_progress.CumulativeOnlyProgressCollector.collect (Runtime class dictionary)
- quest_progress.CumulativeOnlyProgressCollector — DECLARES_METHOD → quest_progress.CumulativeOnlyProgressCollector.validate (Runtime class dictionary)
- quest_progress.CumulativeOnlyProgressCollector — INHERITS → quest_progress.IDataCollector (Runtime class __bases__)
- quest_progress.IDataCollector — DECLARES_METHOD → quest_progress.IDataCollector.collect (Runtime class dictionary)
- quest_progress.IDataCollector — DECLARES_METHOD → quest_progress.IDataCollector.validate (Runtime class dictionary)
- quest_progress.IDataCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress.IProgressBuilder — DECLARES_METHOD → quest_progress.IProgressBuilder.build (Runtime class dictionary)
- quest_progress.IProgressBuilder — DECLARES_METHOD → quest_progress.IProgressBuilder.getTemplateID (Runtime class dictionary)
- quest_progress.IProgressBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.checkIsCompleted (Runtime class dictionary)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.getProgress (Runtime class dictionary)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.getProgressID (Runtime class dictionary)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.isChanged (Runtime class dictionary)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.markAsVisited (Runtime class dictionary)
- quest_progress.IProgress — DECLARES_METHOD → quest_progress.IProgress.updateProgress (Runtime class dictionary)
- quest_progress.IProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._ProgressStorage__addBuilder (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._ProgressStorage__escapeFailedStateForOrGroup (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._ProgressStorage__tryToGetBattlesUniqueVehiclesFromProgresses (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._collectProgressInfo (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._createProgress (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage._getBuilders (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.getAdditionalProgressIDs (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.getMainProgress (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.getProgress (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.getProgresses (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.save (Runtime class dictionary)
- quest_progress.ProgressStorage — DECLARES_METHOD → quest_progress.ProgressStorage.update (Runtime class dictionary)
- quest_progress.ProgressStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress._markAsChanged (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress._setCfg (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.checkIsCompleted (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getCountDown (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getDependsOnProgressID (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getParam (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getProgress (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getProgressID (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getState (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getUniqueBattlesCount (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getUniqueVehicles (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.getVisibleScope (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.isAward (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.isChanged (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.isCumulative (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.isMain (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.markAsVisited (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.setState (Runtime class dictionary)
- quest_progress.Progress — DECLARES_METHOD → quest_progress.Progress.updateProgress (Runtime class dictionary)
- quest_progress.Progress — INHERITS → quest_progress.IProgress (Runtime class __bases__)
- quest_progress.ValueProgressBuilder — DECLARES_METHOD → quest_progress.ValueProgressBuilder.build (Runtime class dictionary)
- quest_progress.ValueProgressBuilder — DECLARES_METHOD → quest_progress.ValueProgressBuilder.getTemplateID (Runtime class dictionary)
- quest_progress.ValueProgressBuilder — INHERITS → quest_progress.IProgressBuilder (Runtime class __bases__)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress._setCfg (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.checkIsCompleted (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.getGoal (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.getProgress (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.getValue (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.isDynamicGoal (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.setGoal (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.setValue (Runtime class dictionary)
- quest_progress.ValueProgress — DECLARES_METHOD → quest_progress.ValueProgress.updateProgress (Runtime class dictionary)
- quest_progress.ValueProgress — INHERITS → quest_progress.Progress (Runtime class __bases__)
- quest_progress.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:31Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 151 relationships.
