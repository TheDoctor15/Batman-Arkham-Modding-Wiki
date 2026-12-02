---
icon: terminal
---

# Console Commands

Console commands allow us to manipulate the game while its running, which means that they are very useful for testing purposes.

A link to every possible console command is found here:&#x20;

{% embed url="https://docs.unrealengine.com/udk/Three/ConsoleCommands.html" %}

***

## Enabling the console

{% hint style="danger" %}
The game will crash when having nvidia physx turned on in your games graphics settings.

Turn those off.
{% endhint %}

There have been multiple tools and tutorials for enabling the console take for example this tutorial video by MrJag:

{% embed url="https://youtu.be/NcvzZl5vXng?si=i62LTmuKWNrVXo2i" %}

***

## Running commands with keybinds

To achieve this we will be creating a new file named BmInput.ini. We can put this in any DLC folder.

{% code overflow="wrap" %}
```ini
[Engine.DebugCameraInput]
; commands to be used when using the debug camera
.Bindings=(Name="", Command="", Shift=false, Control=false, Alt=false, bIgnoreShift=false, bIgnoreCtrl=false, bIgnoreAlt=false)

[Engine.PlayerInput]
; commands to be used anytime
.Bindings=(Name="", Command="", Shift=false, Control=false, Alt=false, bIgnoreShift=false, bIgnoreCtrl=false, bIgnoreAlt=false)

```
{% endcode %}

### .Bindings property reference

| Property     | Type    | Explanation                                                                                                                       |
| ------------ | ------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Name         | String  | The key needing to be pressed on your keyboar to run the command. For example: F3                                                 |
| Command      | String  | <p>The command you want to run, multiple commands can be input to by dividing them like this:<br>Command="cmd1 | cmd2 | cmd3"</p> |
| Shift        | Boolean | If the SHIFT button on your keyboard is ought to be pressed together with the key defined at Name to run the command              |
| Control      | Boolean | If the CTRL button on your keyboard is ought to be pressed together with the key defined at Name to run the command               |
| Alt          | Boolean | If the ALT button on your keyboard is ought to be pressed together with the key defined at Name to run the command                |
| bIgnoreShift | Boolean | Wether the SHIFT button should be ignored. This means that the command will run regardless of SHIFT being pressed or not.         |
| bIgnoreCtrl  | Boolean | Wether the CTRL button should be ignored. This means that the command will run regardless of CTRL being pressed or not.           |
| bIgnoreAlt   | Boolean | Wether the ALT button should be ignored. This means that the command will run regardless of ALT being pressed or not.             |

***

## Running commands from .txt file

Often time we want to run multiple commands at once, while possible putting 10 command lines inside a single binding in BmInput.ini is excessive and gets messy quickly.

A solution to this problem is putting all the commands neatly in a .txt file like so:

{% code title="Batman Arkham Knight\Binaries\MyConsoleCommands.txt" overflow="wrap" %}
```typescript
set Engine.Material Wireframe true
set BmGame.MPawnPlayerHarleyQuinnBase bDebugHarleyMayhemMode 1
set BmGame.RPawnVillain bShouldPreventFinalBlowCam 0
```
{% endcode %}

Now inside BmInput.ini we can run all these commands when pressing F1 like this:

```ini
[Engine.PlayerInput]
.Bindings=(Name="F1",Command="exec MyConsoleCommands.txt")
```

