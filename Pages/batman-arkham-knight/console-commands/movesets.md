---
hidden: true
---

# Movesets

Using console commands one can alter the players moveset. This page will teach you how to make your own movesets using console commands.

***

Batman: Arkham Knight knows 4 editable move lists:

1. AutoStrikeList; This list handles strikes like punches.
2. CounterList; This list handles counters
3. TakedownList; This list handles takedowns
4. SimultaneousCounterList; This list handles counters against multiple enemies

They are edited via the following commands:

```javascript
Set RPawnPlayerCombat TakedownList ()
Set RPawnPlayerCombat CounterList ()
Set RPawnPlayerCombat AutoStrikeList ()
Set RPawnPlayerCombat SimultaneousCounterList ()
```

***

### TakedownList

#### properties

| Name                  | Type      | Explanation |
| --------------------- | --------- | ----------- |
| TakedownAnimset       | Reference |             |
| TakedownTargetAnimset | Reference |             |
| TakedownAnimName      | Name      |             |
| takedownType          | Enum      |             |
|                       |           |             |
|                       |           |             |

#### Format example



***

### CounterList

#### properties

| Name                 | Type | Explanation |
| -------------------- | ---- | ----------- |
| CounterAnimset       |      |             |
| CounterTargetAnimset |      |             |
| CounterAnimName      |      |             |
|                      |      |             |

#### Format example



***

### AutoStrikeList

#### properties

| Name | Type | Explanation |
| ---- | ---- | ----------- |
|      |      |             |
|      |      |             |
|      |      |             |

#### Format example



