---
icon: user
---

# Adding Skins

This page will show you the basics of adding Skins to Batman: Arkham Knight. Infomrally known as new suit slots.

{% hint style="info" %}
All the information from this page has been copied from:\
`"C:\Program Files (x86)\Steam\steamapps\common\Batman Arkham Knight\BmGame\Config\DefaultGame.ini"`

Explanations of everything written here can be found in that file.
{% endhint %}

***

## Choosing a base

To start adding your own skins you need to use a couple base files. You can copy an exisitng DLC like new52 or&#x20;

***

## Folder Structure

This is how your own mods folder structure should look like:

...\Batman Arkham Knight\DLC\\\<Numbered Folder>\\\<Mod Name>\\

* [Config](./#config)\
  •   BmGame.ini
* [CookedPCConsole](./#cookedpcconsole)\
  •   [Playable\_\<Character>\_\<Name>\_SF.upk](./#playable)\
  •   [Showcase\_\<Players/Characters>\_\<Name>](../skin-showcase/)\
  •   [Showcase\_UI\_\<Item>\_SF](./#showcase-ui)
* [Localization](./#localization)\
  •   INT\
  &#x20;     •   GFxUI.int

***

## Config

Inside the Config folder you're ought to place a file named `BmGame.ini` .\
This file is used to configure how and where your character will appear in the showcase menu.

### Camera

While nice to have, for most skin mods its unneunnecessary to utilize.\
`HumanS` ,`HumanM` & `HumanL` should suffice for most character showcases, with S, M & L meaning Small, Medium & Large.\
However if these don't suit your needs there are a range to choose from inside: \
`"...\Batman Arkham Knight\BmGame\Config\DefaultGame.ini"`&#x20;

If however you still can't find one that works for you, you can make a camera of your own.&#x20;

{% code title="Format example in BmConfig.ini" overflow="wrap" fullWidth="false" %}
```ini
.ShowcaseCameras=( Name="Batmobile", 		VantagePosition=(X=228.667,  Y=590.167, Z=83.625), 	VantageLookAt=(X=90.828,  Y=--511.976,  Z=78.12),   VantageFOV=50.0, InspectHeights=(X=100.0, Y=100.0,  Z=200.0,   W=50.0), 	InspectAngles=(X=5.0, Y=-30.0, Z=250.0, W=-20.0), 	InspectFOVs=(X=80.0, Y=70.0, Z=20.0),	InspectDistance=700.0 )
```
{% endcode %}

<table><thead><tr><th width="149.79998779296875">Property</th><th width="99.79998779296875">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>Name</td><td>String</td><td>A unique name which gets referenced below, by an element in the ShowcaseItems list </td></tr><tr><td>VantagePosition</td><td>Vector3</td><td>An X,Y,Z position which the camera should be at while in vantage mode (ie. during UI navigation)</td></tr><tr><td>VantageLookAt</td><td>Vector3</td><td>An X,Y,Z position of the point that the camera should be looking at while in vantage mode (ie. during UI navigation)</td></tr><tr><td>VantageFOV</td><td>Float</td><td>The FOV of the camera while in vantage mode (ie. during UI navigation)</td></tr><tr><td>InspectHeights</td><td>Vector4</td><td>The minimum[X], default[Y], maximum[Z], and far[W] heights which the camera can look at while in inspect mode (ie. up close camera)</td></tr><tr><td>InspectAngles</td><td>Vector4</td><td>The camera pitch at the minimum height[X], the camera pitch at the maximum height[Y], and the starting camera yaw when first entering inspect mode[Z], far zoom angle - defaults to center of x &#x26; y [W]</td></tr><tr><td>InspectFOVs</td><td>vector3</td><td>The minimum[X], default[Y], and maximum[Z] zoom of the camera while in inspect mode (ie. up close camera)</td></tr><tr><td>InspectDistance</td><td>Float</td><td>The distance of the camera from the look at position in inspect mode, taking the height position, with the current pitch and yaw, and pushing out this distance from that point</td></tr></tbody></table>



### Showcase Items

These exist to add your character to the showcase menu. Necessary to make your skin mod selectable.

{% code title="Format example in BmConfig.ini" overflow="wrap" fullWidth="false" %}
```ini
.ShowcaseItems=( Page="Players", Item="BatmanPristine", Skin="Playable_Batman_Pristine", Levels="Showcase_Ambient_Background|Showcase_Players_BatmanV2Pristine", Camera="HumanL", SortIndex=102 )
```
{% endcode %}

<table><thead><tr><th width="100.199951171875">Property</th><th width="149.79998779296875">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>Page</td><td>String</td><td>The name of the Tab which this showcase item appears on <br>Possible inputs are:<br>"Batmobiles", "Players", "Characters", "Vehicles"<br>While any other inputs can be used they often will not have proper icons. </td></tr><tr><td><br>Item</td><td>String</td><td>The unique name of this showcase item, which gets used for tracking, titles and descriptions ("$GFxUI.Showcase." + Item) and description ("$GFxUI.Showcase." + Item + "_Desc")</td></tr><tr><td>Skin</td><td>Optional, String</td><td>The package of a skin which is associated with this showcase item, which allows it to be selectable as a playable character skin<br>Which is the package name without _SF</td></tr><tr><td>Levels</td><td>String</td><td>A '|' delimited string of UMAPs which get loaded when this showcase item is highlighted.</td></tr><tr><td>Camera</td><td>String</td><td>The camera definition (<a href="./#camera">above</a>) which should be used when viewing this showcase item</td></tr><tr><td>SortIndex</td><td>Integer</td><td>The place in the tab where the item is placed.<br>Batmobiles: 0 - 99<br>Batman: 100 - 199<br>Robin: 200 - 299<br>Catwoman: 300 - 399<br>Nightwing: 400 - 499<br>Harley Quinn: 500 - 599<br>Red Hood: 600 - 699<br>Character Trophies: 1000</td></tr><tr><td>DLC</td><td>Boolean</td><td>Determines whether this item was purchased as DLC<br>When true a black exclamation mark with an orange box will be added to the top left corner of the ShowcaseUI</td></tr><tr><td>Unlocked</td><td>Boolean</td><td>Determines whether this item is unlocked</td></tr></tbody></table>

### Unified fomat example

{% code title="BmGame.ini" fullWidth="false" %}
```ini
[BmGame.RGameInfo]
+DLCBundlesInstalled="SkinNew52"

; Needs to be included to unlock default version of skin
.ShowcaseItems=( Page="Players", Item="BatmanMk2", Skin="Playable_Batman_Std", Levels="Showcase_Ambient_Background|Showcase_Players_Batmanmk2", Camera="HumanL", SortIndex=100, Unlocked=TRUE )
.ShowcaseItems=( Page="Players", Item="Robin", Skin="Playable_Robin_Std", Levels="Showcase_Ambient_Background|Showcase_Players_Robin", Camera="HumanL", SortIndex=200, Unlocked=TRUE )
.ShowcaseItems=( Page="Players", Item="Catwoman", Skin="Playable_Catwoman_Std", Levels="Showcase_Ambient_Background|Showcase_Players_Catwoman", Camera="HumanM", SortIndex=300, Unlocked=TRUE )
.ShowcaseItems=( Page="Players", Item="Nightwing", Skin="Playable_Nightwing_Std", Levels="Showcase_Ambient_Background|Showcase_Players_Nightwing", Camera="HumanM", SortIndex=400, Unlocked=TRUE )
.ShowcaseItems=( Page="Players", Item="DLCHarleyQuinn", Skin="Playable_DLCHarleyQuinn_Std", Levels="Showcase_Ambient_Background|Showcase_Characters_Harley", Camera="HumanM", SortIndex=500, DLC=TRUE, Unlocked=TRUE )
.ShowcaseItems=( Page="Players", Item="DLCRedhood", Skin="Playable_DLCRedHood_Std", Levels="Showcase_Ambient_Background|Showcase_Players_DLCRedhood", Camera="HumanL", SortIndex=600, DLC=TRUE, Unlocked=TRUE )

; New camera's
.ShowcaseCameras=( Name="MyCamera", VantagePosition=(X=350.0, Y=-200.0, Z=225.0),	VantageLookAt=(X=0.0, Y=35.0, Z=140.0),		VantageFOV=25.0, InspectHeights=(X=5.0,  Y=160.0, Z=195.0),	InspectAngles=(X=-5.0, 	Y=0.0, 		Z=210.0),	InspectFOVs=(X=50.0, Y=30.0, Z=5.0),	InspectDistance=350.0 )

; New character skins
.ShowcaseItems=( Page="Players", Item="MyName", Skin="Playable_Batman_MyCharName", Levels="Showcase_Ambient_Background|Showcase_Players_MyCharName", Camera="HumanL", SortIndex=100 )
```
{% endcode %}

## CookedPCConsole

This is the folder that will contain your packages. In theory you can name this folder anything you want, however its common practice to keep the name as CookedPCConsole.

### Playable

The playable (std) contains your skin's looks during gameplay, thats the reason why its called the playable.

{% hint style="info" %}
Not to confuse with the playable without std in the name, that one handles all the charaters movement and behaviour.\
**Playable\_Nightwing\_Std\_SF**: The skin and the looks.\
**Playable\_Nightwing\_SF**: The character and the behaviour.

For this page we are looking at the skin and the looks :)
{% endhint %}

### Showcase

The showcase refers to the skin inside the showcase menu.

{% content-ref url="../skin-showcase/" %}
[skin-showcase](../skin-showcase/)
{% endcontent-ref %}

### Showcase UI

The icon of your skin inside the showcase menu.

{% content-ref url="../skin-showcase/showcase-ui.md" %}
[showcase-ui.md](../skin-showcase/showcase-ui.md)
{% endcontent-ref %}

## Localization

Localization is used to add a title and description to your showcase. It's recommended to have this, otherwise it will appear blank.&#x20;

Localization means adapting content for a specifc region, in this case its language.

{% hint style="info" %}
For all Localization possibilities take a peek inside this folder:\
`"...\Batman Arkham Knight\BmGame\Localization"` \
For the sake of this documentation only `[Showcase]` will be explained.
{% endhint %}

Inside the Localization folder you can add all the languages shown below. For english, AKA the default language, refer to the INT folder. When no other languages are added the game will automatically take the INT localization.

<div align="left"><figure><img src="../../.gitbook/assets/image (23).png" alt=""><figcaption></figcaption></figure></div>

Inside every folder a `GFxUI.<extension>` should be present. For `<extension>` take the name of the language folder. So for example:\
Inside the `INT` folder it will be `GFxUI.int` .\
Inside the `FRA` folder it will be `GFxUI.fra` .

While the files have a different file extension they all have the same format. The INI format, just like the BmGame.ini file.

To give your skin a title and description you need the item name you defined in the Showcase Item.

An example of how this would be setup:

{% code title="BmConfig.ini" %}
```ini
.ShowcaseItems=( Page="Players", Item="BatmanPristine", Skin="Playable_Batman_Pristine", Levels="Showcase_Ambient_Background|Showcase_Players_BatmanV2Pristine", Camera="HumanL", SortIndex=102 )
```
{% endcode %}

{% code title="GFxUI.int" %}
```ini
[Showcase]
BatmanPristine=BATSUIT V8.04
BatmanPristine_Desc=Pristine Edition - Resistant to wear and tear
```
{% endcode %}
