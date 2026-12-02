---
description: Intermediate
icon: person-running-fast
cover: ../../.gitbook/assets/Screenshot 2025-05-02 225533.png
coverY: 193.78438661710038
---

# Showcase Pose

To make your showcases just a tad bit more fancy you'd like to have your showcase animate with a different then usual common poses.

This guide will show you how to add your own animations to your showcases.

## Finding the animation you want

Sadly, at the time of writing this guide it is not possible to make your own custom animations.\
Luckily, the game has an ababundance of cool usable animations!

The most simplest showcases you can find for some quick succesion is in the showcase menu. \
Take for example the Suicide Squad Kill The Justice League Deathstroke skin created by TheArkhamDoctor that makes use of the Deathstroke showcase pose.

<div><figure><img src="../../.gitbook/assets/Screenshot 2025-05-03 021638.png" alt=""><figcaption><p>Deathstroke base game</p></figcaption></figure> <figure><img src="../../.gitbook/assets/Screenshot 2025-05-03 021616.png" alt=""><figcaption><p>SSKTJL Deathstroke mod with a showcase pose</p></figcaption></figure></div>

{% hint style="info" %}
For the sword in the hand you can head over to [this](extra-meshes-in-hand.md) page, its recommended following that guide after you finished this one
{% endhint %}

When you found the animation you want ingame, you need to find the AnimSet inside the showcase package.\
Deathstrokes AnimSet is findable in `Showcase_Characters_Deathstroke.upk` . This is the asset path:\
`TheWorld\PersistentLevel\Baked_CV_Deathstroke_Anim_0.AnimSet` .

## Adding the animation to your showcase

Firstly import the AnimSet you want, with all children, in your package inside the `TheWorld\PersistentLevel\` path.\
Expand the AnimSet and open the `AnimSequence` . Look for the `SequenceName` and note the name down.

<figure><img src="../../.gitbook/assets/UPKE_SequenceName.png" alt=""><figcaption></figcaption></figure>

Next, locate the `InterpGroup` object that has the `InterpTrackAnimControl` object as child.\
Open the `InterpGroup` and look for the `GroupAnimSets` property and reference in there the `AnimSet` you imported.

<figure><img src="../../.gitbook/assets/UPKE_InterpGroup.png" alt=""><figcaption></figcaption></figure>

After, open the `InterpTrackAnimControl` shown in the image above, marked in blue.\
And put the `SequenceName` you noted above in the `AnimSeqName` property.

<figure><img src="../../.gitbook/assets/UPKE_InterpTrackAnimControl.png" alt=""><figcaption></figcaption></figure>

And thats it, now it should appear ingame.

{% hint style="info" %}
If you want animations to play after eachother you can add to the **AnimSeqs** array inside the **InterpTrackAnimControl** asset.

Do make sure start time is configured correctly, you can find how long an animation takes in its **AnimSequence** asset under the property **SequenceLength**.
{% endhint %}

## Tweaking the animation

Sometimes you'd like to change what bones are animated by the `AnimSet`. As example you can look at TheArkhamDoctor's Deathstroke showcase where the neck isn't rotated while in the original animation it is.

To stop bones from being animated by the `AnimSet` you need to remove them from the `TrackBoneNames` array property. Look up the name of the bone you want to not be animated and rename it to `none`.

<figure><img src="../../.gitbook/assets/UPKE_TrackBoneNamesPointer.png" alt=""><figcaption></figcaption></figure>

<div><figure><img src="../../.gitbook/assets/Screenshot 2025-05-03 032047.png" alt=""><figcaption></figcaption></figure> <figure><img src="../../.gitbook/assets/Screenshot 2025-05-03 032113.png" alt=""><figcaption></figcaption></figure></div>
