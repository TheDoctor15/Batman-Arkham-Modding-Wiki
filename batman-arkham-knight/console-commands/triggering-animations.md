# Triggering animations

When you want to test how a certain animation looks ingame you can use console commands as a quick and easy solution for this.

First make sure the Animset containing the animation you want to play is actually loaded, its recommended to place it in bmgame for example.

next run this console command:

{% code overflow="wrap" %}
```typescript
Set RPawnPlayerCombat AutoStrikeList ((StrikeAnimName="SEQUENCENAME",StrikeAnimset=AnimSet'ANIMSET_PATH',StrikeRange=SR_Close,StrikeStrength=SS_Strong,StrikeHand=SH_Left,StrikeDirection=SD_Right,Strike_PlayerStrikingBone=BONE_L_Foot,Strike_TargetImpactBone=BONE_Head,DamageForceMultiplier=1.000000,DamageARF=ARF_SpinRight,bCanBeFinalBlow=True,bCanPerformWithNoTarget=True,bCanPerformOnBlocker=True,bPrimeHitReaction=True,bCanBeMirrored=True,CombatSetID=1,bActive=False,PrevStrikeHand=SH_None,PrevStrikeTurnMotion=STM_None,StrikeTurnMotion=STM_None,bForceRespectHandedness=False,bForceRespectDirection=False))
```
{% endcode %}

Where in **SEQUENCENAME** is the name of the anim sequence you want to play.\
And where **ANIMSET\_PATH** is the path of the animset containing the sequence.

Now all you have to do is left click and your animation will be triggered.

<figure><img src="../../.gitbook/assets/image (25).png" alt=""><figcaption></figcaption></figure>

***

## For example:

Lets say we want to trigger the Run\_Forward animation from Batmans movement.\
This one to be precise:

<figure><img src="../../.gitbook/assets/image (24).png" alt=""><figcaption></figcaption></figure>

The SequenceName is `Run_Forward`\
And the Animset path is `Anim_Batman_Movement.Code.BM_Movement`

So our console command will look like this:

{% code overflow="wrap" %}
```typescript
Set RPawnPlayerCombat AutoStrikeList ((StrikeAnimName="Run_Forward",StrikeAnimset=AnimSet'Anim_Batman_Movement.Code.BM_Movement',StrikeRange=SR_Close,StrikeStrength=SS_Strong,StrikeHand=SH_Left,StrikeDirection=SD_Right,Strike_PlayerStrikingBone=BONE_L_Foot,Strike_TargetImpactBone=BONE_Head,DamageForceMultiplier=1.000000,DamageARF=ARF_SpinRight,bCanBeFinalBlow=True,bCanPerformWithNoTarget=True,bCanPerformOnBlocker=True,bPrimeHitReaction=True,bCanBeMirrored=True,CombatSetID=1,bActive=False,PrevStrikeHand=SH_None,PrevStrikeTurnMotion=STM_None,StrikeTurnMotion=STM_None,bForceRespectHandedness=False,bForceRespectDirection=False))
```
{% endcode %}

Now upon left clicking, Batman will run forward.
