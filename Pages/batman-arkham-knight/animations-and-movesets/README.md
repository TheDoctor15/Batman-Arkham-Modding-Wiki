---
icon: person-running-fast
---

# Animations and Movesets

Animations are simply said used to animate skeletal meshes. Its the core of making characters come to life.

{% hint style="info" %}
As of now custom animations are not possible, we can only manipulate existing ones to a certain extend
{% endhint %}

In this section you will learn how to use animations for your mods. Alot of how animations work is explained here too:

{% embed url="https://docs.unrealengine.com/udk/Three/AnimatorHome.html" %}

{% embed url="https://docs.unrealengine.com/udk/Three/AnimationHome.html" %}

***

## Understanding root based motion

All Arkham games (Excluding Shadow), use root based motion. \
'Put simply, Root Motion is the motion of a character that is based off animation from the root bone of the skeleton.'

One can take from this that the root bone of the skeleton defines the position in the world.\
In Umodel by Gildor this can be seen in animation sequences like walking and running.

When working with animation modding it is good to keep this in the back of your mind.

{% hint style="info" %}
[https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion?application\_version=4.27](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion?application_version=4.27)
{% endhint %}

***

## AnimSets and AnimSequences

Before we begin we need to understand the structure of how animation assets work.

We start with the AnimSet, you can see this asset as a collection of Animation Sequences.\
Besides being a collection it also defines which bones are tracked by the animations. This is done in the TrackBoneNames array.

Now we come to the AnimSequence often called tracks, this asset holds all the animation data. There are a few important properties to look at:\
**SequenceName:** Name of the animation sequence, for example walking.\
**Notifies:** Triggers a specific event at a specific time, for example let a sound being played.\
**SequenceLength:** Time in seconds from begin to end.\
**NumFrames:** Amount of frames the animation has.\
**RawFramerate:** The amount of frames played per second.\
**EmbeddedFaceFXAnim**: Can play a facial animaion together with the animation.\
**RawAnimationData:** The actual animation data.

