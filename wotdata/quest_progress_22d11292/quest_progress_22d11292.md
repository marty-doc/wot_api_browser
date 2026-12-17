# quest_progress runtime API

- Module: quest_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:40Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### quest_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.AllProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.AllProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.AllProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getAdditionalProgressIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getInitialValueForUpdate

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getMainProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getProgress

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getProgressBeforeFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.getProgresses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseBattleSeriesUntilCompleteOrFail

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progressID", 
      "result", 
      "mainID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseCounterSeriesUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "seriesProgressID", 
      "inBattleProgressID", 
      "inBattleKey", 
      "inBattleValue", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseCounterUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "progressID", 
      "key", 
      "value", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseEveryProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "attemptsID", 
      "value", 
      "mainProgressID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseSeriesUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "seriesProgressID", 
      "inBattleProgressID", 
      "inBattleValue", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseSumProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "progressIDs", 
      "attemptsID", 
      "values", 
      "mainProgressIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.increaseUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progressID", 
      "value", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isAward

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isFinished

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isMultiplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isPreliminaryCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.isZero

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setFailedIfNotCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setWasCompleted

- Kind: method
- Signature: (self, progressID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setWasFailed

- Kind: method
- Signature: (self, progressID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.setZero

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.updateIfConditionsAreAlreadySolved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.updateUntilComplete

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progressID", 
      "value", 
      "isMainProgressCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.wasCompleted

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BaseQuestProgress.wasFailed

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BaseQuestProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goal", 
      "battlesLimit"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### quest_progress.BattlesSeries.addBattle

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getBattlesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getFailedBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.getSuccessfullBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.isZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.setBattles

- Kind: method
- Signature: (self, battles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.setGoal

- Kind: method
- Signature: (self, goal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.setZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeries.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeries", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeriesProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.BattlesSeriesProgressBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progressID", 
      "progressData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BattlesSeriesProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BattlesSeriesProgressBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BinaryProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "quest_progress.BinaryProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDelay"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### quest_progress.BinaryProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BinaryProgress.isDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BinaryProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.BinaryProgressBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progressID", 
      "progressData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.BinaryProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.BinaryProgressBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CONFIG_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.ChangedProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ChangedProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ChangedProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### quest_progress.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### quest_progress.CounterProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueGoal", 
      "totalGoal"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### quest_progress.CounterProgress.addValue

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getTotalGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getUniqueCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getUniqueGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.getUniqueKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.setCounter

- Kind: method
- Signature: (self, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.CounterProgressBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progressID", 
      "progressData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CounterProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CounterProgressBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CumulativeOnlyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.CumulativeOnlyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.CumulativeOnlyProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.CumulativeOnlyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IDataCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.IDataCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IDataCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IDataCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.IProgressBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progressID", 
      "progressData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.IProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.IProgressBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.PROGRESS_TEMPLATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 19, 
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
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress._setCfg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "isMain", 
      "countdown", 
      "visibleScope", 
      "isCumulative", 
      "params", 
      "isAward", 
      "dependsOnProgressID", 
      "uniqueVehicle", 
      "uniqueBattlesCount", 
      "battlesUniqueVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "<default:__builtin__.tuple>", 
      "False", 
      "", 
      "False", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getCountDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getDependsOnProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getParam

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getUniqueBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getUniqueVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.getVisibleScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.isAward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.isCumulative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.isMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.Progress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.Progress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "builder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage._ProgressStorage__escapeFailedStateForOrGroup

- Kind: method
- Signature: (self, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage._ProgressStorage__tryToGetBattlesUniqueVehiclesFromProgresses

- Kind: method
- Signature: (self, savedProgresses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "savedProgresses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage._collectProgressInfo

- Kind: method
- Signature: (self, dataCollector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataCollector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage._createProgress

- Kind: method
- Signature: (self, progressID, configData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "configData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage._getBuilders

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.getAdditionalProgressIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.getMainProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.getProgress

- Kind: method
- Signature: (self, progressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.getProgresses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ProgressStorage.update

- Kind: method
- Signature: (self, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 9, 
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
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goal", 
      "dynamicGoal"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### quest_progress.ValueProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.isDynamicGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.setGoal

- Kind: method
- Signature: (self, goal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "quest_progress.ValueProgressBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progressID", 
      "progressData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.ValueProgressBuilder.getTemplateID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_progress.ValueProgressBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.hasCorrespondedCamouflage

- Kind: function
- Signature: (vehDescr, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_progress.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### quest_progress.viewitems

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

### quest_progress.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 1, 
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

- 2026-12-17T13:11:40Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 151 relationships.
