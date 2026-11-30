---
icon: drum
---

# Notifies

Notifies are events triggered by an animation.

To use notifies simply open the **notifies** array. Add a new **AnimNotifyEvent**.\
Set the **Time** property to when you want your notify to be played (in seconds).\
Finally reference the your notify object, described below, in the **Notify** property.

<figure><img src="../../.gitbook/assets/image (77).png" alt=""><figcaption></figcaption></figure>

***

## Notify types

{% hint style="warning" %}
## All these notifies are pretty self explanatory, this is why we will provide a base explanation of each one.
{% endhint %}

### Sound notify

The sound notify is of type `AnimNotify_Sound`. It has one important property:\
**EventName**: References an AKEvent which plays a sound.

The **CookedAndBackUpEventName** property is the reference as a string. It is not needed to play a sound.

### Particle notify

The particle notify is of type `RAnimNotify_SpawnParticleFX`. \
The property referencing the particle is called **ParticleSystem** (offset 68) it references objects with type ParticleSystem.

The enum **BoneOrSocket** allows for three inputs: BOSS\_Bone, BOSS\_Socket, BOSS\_MAX.\
It does what its called. You can define if the spawn location of the particle is at a bone or socket.

The property called **SocketName** (offset 58) allows as input the name of the socket or bone (depending on what you set the previous property at).

The bool with offset 70 controls all the boolean properties, you can find these back in the descriptor. \
You can read [here](../useful-knowledge/boolean-representation.md) about how booleans work in Arkham Knight.

{% hint style="info" %}
When using a bone set the bool with offset 70 to 1.
{% endhint %}

### Script notify

The script notify is of type `RAnimNotify_Script`.

Simply said script notifies allows you to execute an specific function from a class.

### Strike contact notify

The strike contact notify is of type `RAnimNotify_StrikeContact`.

Strike contact handles, as the name implies, the strikes. It's the notify that's responsible for making the game detect the strike attack.

The properties work the same as the AutoStrikeList.

### Counter hit notify

The counter hit notify is of type `RAnimNotify_CounterHit`.

This notify does the same as talked about above, but for counters, so we wont go into it, instead you should apply the logic read before.

### Takedown notify

The takedown notify is of type `RAnimNotify_Takedown`.

This notify does the same as talked about above, but for takedowns, so we wont go into it, instead you should apply the logic read before.
