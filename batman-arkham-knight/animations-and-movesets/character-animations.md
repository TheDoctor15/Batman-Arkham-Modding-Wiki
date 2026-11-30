---
icon: person-walking
---

# Character animations

Every character has its own set of animations. Every character has its own assets referencing what animsets the character use. This asset has the type `RPawnPlayerConfig`.

{% hint style="danger" %}
## The `RPawnPlayerConfig` only supports movement and strikes, other combat moves are in the SetupPlayerSpecificCombatAnimsets function. Sadly UPK Explorer does not support functions. Editing this function has to be done via hex editing.
{% endhint %}

<table><thead><tr><th width="143.4000244140625">Character</th><th width="250.199951171875">Package</th><th>RPawnPlayerConfig Path</th></tr></thead><tbody><tr><td>Batman</td><td>Startup.upk</td><td>Player_Anim_Config\Batman_Anim_Config</td></tr><tr><td>Robin</td><td>Playable_Robin_SF.upk</td><td>Player_Anim_Config\Robin_Anim_Config</td></tr><tr><td>Robin (DLC)</td><td>Playable_Robin0_SF.upk</td><td>DLC_Player_Anim_Config\Robin\Robin_Anim_Config_DLC</td></tr><tr><td>Nightwing</td><td>Playable_Nightwing_SF.upk</td><td>Player_Anim_Config\Nightwing_Anim_Config</td></tr><tr><td>Nightwing (DLC)</td><td>Playable_Nightwing0_SF.upk</td><td>DLC_Player_Anim_Config\Nightwing\Nightwing_Anim_Config_DLC</td></tr><tr><td>Catwoman</td><td>Playable_Catwoman_SF.upk</td><td>Player_Anim_Config\Catwoman_Anim_Config</td></tr><tr><td>Catwoman (DLC)</td><td>Playable_Catwoman0_SF.upk</td><td>DLC_Player_Anim_Config\Catwoman\Catwoman_Anim_Config_DLC</td></tr><tr><td>Azreal</td><td>Playable_Azrael_SF.upk</td><td>Player_Anim_Config\Azrael_Anim_Config</td></tr><tr><td>Harley Quinn (DLC)</td><td>Playable_DLCHarleyQuinn_SF.upk </td><td>WBGMDLC_Player_Harley_Anim_Config\HarleyQuinn_Anim_Config</td></tr><tr><td>Red Hood (DLC)</td><td>Playable_DLCRedHood_SF.upk</td><td>WBGMDLC_Player_RedHood_Anim_Config\RedHood_Anim_Config</td></tr><tr><td>Batgirl (DLC)</td><td>Playable_DLCBatgirl_SF.upk</td><td>WBGMDLC_Player_Batgirl_Anim_Config\Batgirl_Anim_Config</td></tr><tr><td>Joker</td><td>Playable_Joker_SF.upk</td><td>Player_Anim_Config\Joker_Anim_Config</td></tr><tr><td>Joker (Ch5)</td><td>Playable_JokerCh5_SF.upk</td><td>Player_Anim_Config\Joker_Anim_Config</td></tr><tr><td>Joker (FPS)</td><td>Playable_JokerFPS_SF.upk</td><td>Player_Anim_Config\JokerFPs_Anim_Config</td></tr><tr><td>Hush</td><td>Playable_BruceWayne_SF.upk</td><td>Player_Anim_Config\BruceWayne_Anim_Config</td></tr><tr><td>James Gordon</td><td>Playable_Gordon_SF.upk</td><td>Player_Anim_Config\Gordon_Anim_Config</td></tr><tr><td>Cop</td><td>Playable_Cop_SF.upk</td><td>Player_Anim_Config\Cop_Anim_Config</td></tr></tbody></table>

## Anim setup for RPawnPlayerConfig

When referencing a new AnimSet in the RPawnPlayerConfig it is essential that these criteria are met:\
1\. The AnimSequence's in the new AnimSet have the same name's and order as the AnimSequence's from the AnimSet you are replacing.\
2\. The Animset has to work with the characters skeleton. Toying with the TrackBoneNames might help in this.&#x20;
